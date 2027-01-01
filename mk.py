import json,re
# put index.json of an-array-of-english-words here as words.json
src=open("words.json").read(); W=[w for w in json.loads(src) if re.fullmatch("[a-z]{5,7}",w)]
T={5:"apple beach bread chair cloud dance earth flame grape heart house juice lemon light money music night ocean paint peace phone piano plant river smile snake stone storm sugar table tiger toast train water whale world bring brush candy clock crown dream drink field floor fruit ghost glass green happy honey horse laugh march mouse pearl pilot pizza plane queen quiet radio robot sheep shirt sleep snail spoon sport story sweet tooth tower truck watch wheat white zebra",
6:"animal banana basket bridge butter camera candle carpet castle cheese circle coffee cookie desert dragon flower forest friend garden guitar hammer island jacket jungle ladder market monkey orange pencil planet pocket rabbit rocket school silver spider spring summer ticket tomato turtle window winter yellow",
7:"balloon blanket brother captain chicken country crystal diamond dolphin evening feather freedom giraffe harvest holiday journey kitchen lantern library machine monster morning mystery octopus package painter penguin picture popcorn pumpkin rainbow teacher thunder village volcano weather whisper"}
s=set(W)
for n,v in T.items():
    assert all(len(x)==n for x in v.split()),n
open("words.js","w").write("const TARGETS="+json.dumps({n:[x for x in v.split() if x in s and x[::-1] not in s and x!=x[::-1]] for n,v in T.items()})+";\nconst DICT=new Set("+json.dumps(" ".join(W))+".slice(0).split(' '));\n")
