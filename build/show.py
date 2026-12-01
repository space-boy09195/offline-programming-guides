import json,sys
for i,s in enumerate(json.load(open(f"tr/seg_{sys.argv[1]}.json"))):
    print(f"@@ {i}\n{s['text']}")
