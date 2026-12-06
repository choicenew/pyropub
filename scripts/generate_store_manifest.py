import os
import json
import glob
from validate_and_generate_assets import run_all_asset_cleaners

WORKSPACE = os.environ.get('GITHUB_WORKSPACE', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VEHEREGO_ASSETS_DIR = os.path.join(WORKSPACE, 'veherego_assets')
CDN_BASE_URL = os.environ.get('CDN_BASE_URL', 'https://cdn.jsdelivr.net/gh/choicenew/pyropub@main/veherego_assets')

def parse_json_metadata(file_path):
    """全自动动态读取 JSON 内部自描述标头与元数据，实现 100% 动态通用解包，零硬编码"""
    if not os.path.exists(file_path):
        return None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if not isinstance(data, dict):
            return None

        # 1. 动态确定 type 强类型标头
        rel_dir = os.path.dirname(os.path.relpath(file_path, VEHEREGO_ASSETS_DIR)).replace('\\', '/')
        top_category = rel_dir.split('/')[0] if rel_dir and rel_dir != '.' else 'common'
        asset_type = data.get('type') or top_category

        # 2. 动态读取自描述名称与描述文案
        name = data.get('manifest_name') or data.get('name') or data.get('id') or os.path.basename(file_path).replace('.json', '')
        name_en = data.get('manifest_name_en') or data.get('name_en') or name
        description = data.get('description') or data.get('summary') or f"VehereGo official {asset_type} assets"

        # 3. 动态确定适用国家/语言代码
        country = data.get('country') or data.get('locale') or '001'
        if '_zh' in file_path or 'zh-Hans' in file_path or 'cn' in file_path:
            country = 'cn'
        elif '_en' in file_path or 'us' in file_path:
            country = 'us'

        # 4. 动态计算真实条数
        rule_count = 0
        for key in ['rules', 'smart_rules', 'signals', 'providers', 'brands', 'patterns', 'apps', 'identity_cards', 'brand_aliases']:
            if key in data and isinstance(data[key], (list, dict)):
                rule_count = len(data[key])
                break

        return {
            "type": asset_type,
            "name": name,
            "name_en": name_en,
            "description": description,
            "country": country,
            "rule_count": rule_count,
        }
    except Exception as e:
        print(f"Warning: Failed to parse metadata from {file_path}: {e}")
        return None

def generate_store_manifest():
    # 1. 运行全量资产标头标准化清洗
    run_all_asset_cleaners()

    all_sources = []
    registered_ids = set()

    # 2. 递归遍历 veherego_assets 目录下所有物理 JSON 资产文件，实现 100% 动态自动扫描与注册
    for json_file in glob.glob(os.path.join(VEHEREGO_ASSETS_DIR, '**', '*.json'), recursive=True):
        fname = os.path.basename(json_file)
        if fname == 'store_manifest.json' or 'configs' in json_file:
            continue

        rel_path = os.path.relpath(json_file, VEHEREGO_ASSETS_DIR).replace('\\', '/')
        meta = parse_json_metadata(json_file)
        if not meta:
            continue

        id_stem = rel_path.replace('/', '_').replace('.json', '').replace('-', '_')
        item_id = f"official_{id_stem}"
        if item_id in registered_ids:
            continue
        registered_ids.add(item_id)

        all_sources.append({
            "id": item_id,
            "name": meta["name"],
            "name_en": meta["name_en"],
            "description": meta["description"],
            "type": meta["type"],
            "source_type": "official",
            "country": meta["country"],
            "rule_count": meta["rule_count"],
            "url": f"{CDN_BASE_URL}/{rel_path.lstrip('/')}"
        })

    store_manifest_out = os.path.join(VEHEREGO_ASSETS_DIR, 'store_manifest.json')
    final_store_manifest = {
        "type": "store_manifest",
        "version": 1,
        "description": "VehereGo Certified Global Subscription Store Catalog Index",
        "updated_at": "2026-10-23T12:00:00Z",
        "cdn_base_url": CDN_BASE_URL,
        "sources": all_sources
    }

    with open(store_manifest_out, 'w', encoding='utf-8') as f:
        json.dump(final_store_manifest, f, ensure_ascii=False, indent=2)

    print(f"Dynamic Store Manifest generation completed! Registered {len(all_sources)} assets dynamically.")

if __name__ == "__main__":
    generate_store_manifest()
