#!/usr/bin/env python3
"""Search the curated API list without issuing network requests."""
import argparse
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CATALOG=ROOT/'references'/'free-geospatial-apis.json'
NONCOMMERCIAL_RX = re.compile(r"\bcc\s*by-nc\b|\bnon-?commercial\b", re.IGNORECASE)


def is_commercial_ok(service):
    if service.get('access') == 'free-noncommercial':
        return False
    if service.get('cost_tier') in ('unavailable', 'trial'):
        return False
    text = ' '.join(str(service.get(k, '')) for k in ('limits', 'attribution', 'caveat'))
    if NONCOMMERCIAL_RX.search(text):
        return False
    return True


def search(services, query='', category='', access='', cost_tier='', free_only=False, commercial_ok=False):
    matches=[]
    for s in services:
        if category and s['category']!=category:
            continue
        if access and s['access']!=access:
            continue
        if cost_tier and s.get('cost_tier')!=cost_tier:
            continue
        if free_only and s.get('cost_tier') not in ('free-self-hosted','free-conditional'):
            continue
        if commercial_ok and not is_commercial_ok(s):
            continue
        searchable=' '.join([s['name'],s['category'],s['coverage'],' '.join(s['use_cases']),s['caveat']]).casefold()
        if query and query.casefold() not in searchable:
            continue
        matches.append(s)
    return matches


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--query',default='')
    p.add_argument('--category',default='')
    p.add_argument('--access',default='')
    p.add_argument('--cost-tier',default='')
    p.add_argument('--free-only',action='store_true',help='exclude trial, commercial, restricted and unavailable services')
    p.add_argument('--commercial-ok',action='store_true',help='exclude free-noncommercial, CC BY-NC, trial, and unavailable services')
    args=p.parse_args()
    services=json.loads(CATALOG.read_text(encoding='utf-8'))['services']
    for s in search(services,args.query,args.category,args.access,args.cost_tier,args.free_only,args.commercial_ok):
        print(f"{s['name']} | {s['category']} | {s['access']} | {s['documentation_url']}")


if __name__=='__main__':
    main()