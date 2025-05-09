#!/usr/bin/env python3
import argparse, json, os, random, sys, yaml

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'recipes')

def load_recipes():
    items = []
    for name in os.listdir(DATA_DIR):
        if name.endswith('.yaml'):
            with open(os.path.join(DATA_DIR, name), 'r') as f:
                items.extend(yaml.safe_load(f) or [])
    return items


def pick_random(recipes, tag=None):
    pool = [r for r in recipes if (not tag or tag in (r.get('tags') or []))]
    if not pool:
        raise SystemExit('No recipes found for given filter')
    return random.choice(pool)


def shopping_list(recipe):
    return [k for k in (recipe.get('ingredients') or [])]


def main():
    ap = argparse.ArgumentParser(prog='reciperelay')
    ap.add_argument('--tag', help='filter by tag')
    ap.add_argument('--list', action='store_true', help='print shopping list')
    ap.add_argument('--json', action='store_true', help='output JSON')
    ap.add_argument('--version', action='store_true', help='print version')
    args = ap.parse_args()

    rs = load_recipes()
    if args.version:
        print(__version__)
        sys.exit(0)
    r = pick_random(rs, args.tag)
    if args.list:
        out = {'shopping_list': shopping_list(r)}
    else:
        out = r
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        if args.list:
            for item in out['shopping_list']:
                print(f"- {item}")
        else:
            print(r.get('title', 'Untitled'))
            print('tags:', ', '.join(r.get('tags') or []))
            print('ingredients (qty):')
            for ing in (r.get('ingredients') or []):
                for k, v in ing.items():
                    print(f"  - {k}: {v}")
            print('steps:')
            for i, s in enumerate(r.get('steps') or [], 1):
                print(f"  {i}. {s}")

if __name__ == '__main__':
    main()
