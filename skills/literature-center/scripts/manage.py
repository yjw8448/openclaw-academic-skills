#!/usr/bin/env python3
"""
文献管理脚本 - 收藏、导出、搜索
"""
import json
import sys
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("/root/.openclaw/workspace/skills/literature-center/data/favorites.json")

def load_favorites():
    """加载收藏的文献"""
    if not DATA_FILE.exists():
        return []
    
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_favorites(favorites):
    """保存收藏的文献"""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(favorites, f, ensure_ascii=False, indent=2)

def add_favorite(doi, title=None, journal=None, year=None, tags=None):
    """收藏文献"""
    favorites = load_favorites()
    
    # 检查是否已收藏
    for fav in favorites:
        if fav.get('doi') == doi:
            print(f"⚠️ 该文献已收藏：{doi}")
            return False
    
    # 添加新收藏
    favorite = {
        'doi': doi,
        'title': title or '',
        'journal': journal or '',
        'year': year or '',
        'tags': tags or [],
        'added_at': datetime.now().isoformat(),
        'notes': ''
    }
    
    favorites.append(favorite)
    save_favorites(favorites)
    
    print(f"✅ 已收藏：{title or doi}")
    return True

def remove_favorite(doi):
    """取消收藏"""
    favorites = load_favorites()
    
    for i, fav in enumerate(favorites):
        if fav.get('doi') == doi:
            removed = favorites.pop(i)
            save_favorites(favorites)
            print(f"✅ 已移除：{removed.get('title', doi)}")
            return True
    
    print(f"❌ 未找到该文献：{doi}")
    return False

def list_favorites(tags=None, limit=20):
    """列出收藏的文献"""
    favorites = load_favorites()
    
    if not favorites:
        print("📭 暂无收藏的文献")
        return
    
    # 按标签筛选
    if tags:
        favorites = [f for f in favorites if any(tag in f.get('tags', []) for tag in tags)]
    
    # 限制数量
    favorites = favorites[:limit]
    
    print(f"📚 收藏的文献（共 {len(favorites)} 篇）\n")
    print("-" * 80)
    
    for i, fav in enumerate(favorites, 1):
        print(f"{i}. {fav.get('title', '无标题')}")
        print(f"   DOI: {fav.get('doi', '无')}")
        print(f"   期刊：{fav.get('journal', '无')} | 年份：{fav.get('year', '无')}")
        if fav.get('tags'):
            print(f"   标签：{', '.join(fav['tags'])}")
        print(f"   收藏时间：{fav.get('added_at', '未知')[:10]}")
        print()

def export_favorites(format='gbt7714'):
    """导出参考文献格式"""
    favorites = load_favorites()
    
    if not favorites:
        print("❌ 没有可导出的文献")
        return
    
    print(f"📤 导出参考文献（格式：{format}）\n")
    print("=" * 80)
    
    for i, fav in enumerate(favorites, 1):
        if format == 'gbt7714':
            # GB/T 7714-2015 格式
            authors = fav.get('authors', ['佚名'])
            if isinstance(authors, list):
                authors_str = ', '.join(authors[:3])
                if len(authors) > 3:
                    authors_str += ', 等'
            else:
                authors_str = authors
            
            citation = f"[{i}] {authors_str}. {fav.get('title', '无标题')}[J]. {fav.get('journal', '无期刊')}, {fav.get('year', '无年份')}."
            if fav.get('doi'):
                citation += f" DOI: {fav['doi']}."
            
        elif format == 'apa':
            # APA 格式
            authors = fav.get('authors', ['Unknown'])
            if isinstance(authors, list):
                authors_str = ', '.join(authors[:3])
                if len(authors) > 3:
                    authors_str += ', et al.'
            else:
                authors_str = authors
            
            citation = f"{authors_str} ({fav.get('year', 'n.d.')}). {fav.get('title', 'No title')}. {fav.get('journal', 'No journal')}."
            if fav.get('doi'):
                citation += f" https://doi.org/{fav['doi']}"
        
        elif format == 'bibtex':
            # BibTeX 格式
            key = fav.get('doi', '').replace('/', '_').replace('.', '_')
            citation = f"""@article{{{key},
  title={{{fav.get('title', 'No title')}}},
  author={{{', '.join(fav.get('authors', ['Unknown']))}}},
  journal={{{fav.get('journal', 'No journal')}}},
  year={{{fav.get('year', 'n.d.')}}},
  doi={{{fav.get('doi', '')}}}
}}"""
        else:
            citation = f"{i}. {fav.get('title', '无标题')}"
        
        print(citation)
        print()

def search_favorites(keyword):
    """搜索收藏的文献"""
    favorites = load_favorites()
    
    results = []
    for fav in favorites:
        if (keyword.lower() in fav.get('title', '').lower() or
            keyword.lower() in fav.get('doi', '').lower() or
            keyword.lower() in ' '.join(fav.get('tags', []))):
            results.append(fav)
    
    if not results:
        print(f"❌ 未找到相关文献：{keyword}")
        return
    
    print(f"🔍 找到 {len(results)} 篇相关文献：\n")
    for fav in results:
        print(f"📄 {fav.get('title', '无标题')}")
        print(f"   DOI: {fav.get('doi', '无')}")
        print()

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="文献管理工具")
    subparsers = parser.add_subparsers(dest='command', help='命令')
    
    # add 命令
    add_parser = subparsers.add_parser('add', help='收藏文献')
    add_parser.add_argument('--doi', required=True, help='DOI')
    add_parser.add_argument('--title', help='标题')
    add_parser.add_argument('--journal', help='期刊')
    add_parser.add_argument('--year', help='年份')
    add_parser.add_argument('--tags', nargs='*', help='标签')
    
    # remove 命令
    remove_parser = subparsers.add_parser('remove', help='取消收藏')
    remove_parser.add_argument('--doi', required=True, help='DOI')
    
    # list 命令
    list_parser = subparsers.add_parser('list', help='列出收藏')
    list_parser.add_argument('--tags', nargs='*', help='按标签筛选')
    list_parser.add_argument('--limit', type=int, default=20, help='显示数量')
    
    # export 命令
    export_parser = subparsers.add_parser('export', help='导出参考文献')
    export_parser.add_argument('--format', choices=['gbt7714', 'apa', 'bibtex'], 
                              default='gbt7714', help='导出格式')
    
    # search 命令
    search_parser = subparsers.add_parser('search', help='搜索收藏')
    search_parser.add_argument('keyword', help='搜索关键词')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        add_favorite(args.doi, args.title, args.journal, args.year, args.tags)
    elif args.command == 'remove':
        remove_favorite(args.doi)
    elif args.command == 'list':
        list_favorites(args.tags, args.limit)
    elif args.command == 'export':
        export_favorites(args.format)
    elif args.command == 'search':
        search_favorites(args.keyword)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
