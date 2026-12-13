#!/bin/sh
# parts/*.html 을 순서대로 이어 붙여 단일 파일 index.html 를 만든다.
cd "$(dirname "$0")/.."
cat parts/p1.html parts/p2.html parts/p3a.html parts/p3b.html parts/p3c.html parts/p4a.html parts/p4b.html > index.html
wc -c index.html
