import json
p='/home/claude/smalik-x-poster/ytq/shorts.json'; q=json.load(open(p))
ids={x['id'] for x in q}
desc="Watch the full bedtime biography, told slowly and calmly: {LONG_URL}\n\nSubscribe and turn on the notification bell for new bedtime biographies.\n\nThe Sleepy Biographer tells the true stories of remarkable lives in a calm voice, for sleep. Narration is AI-generated; the story is based on historical sources.\n\n#SleepStory #History #Shorts"
base=["sleep story","bedtime story for adults","history for sleep","biography","calm narration","the sleepy biographer","hans christian andersen"]
new=[("sleepy-54","s1","2027-01-04T01:34:00Z","He Danced for a Famous Dancer in His Socks","He Danced for a Star in His Socks","andersen ch3",["copenhagen","royal danish theatre","fairy tale author","danish golden age"]),
("sleepy-55","s2","2027-01-05T01:34:00Z","Was The Ugly Duckling Really Andersen's Own Story?","Was the Ugly Duckling Really Andersen?","andersen ch8",["the ugly duckling","fairy tales","gisselfeld","fairy tale history"]),
("sleepy-56","s3","2027-01-06T01:34:00Z","The Emperor's New Clothes Line Added at the Last Minute","The Famous Line Added at the Last Minute","andersen ch7",["the emperor's new clothes","fairy tales","fairy tale history","literature history"]),
("sleepy-57","s4","2027-01-07T01:34:00Z","The Fortune Teller Who Predicted Andersen's Fame","A Fortune Teller's Prediction Came True","andersen ch11",["odense","fortune teller","fairy tale author","denmark history"])]
for sid,s,pa,title,hook,src,tags in new:
    if sid in ids: continue
    q.append({"id":sid,"channel":"sleepy","branch":"feed-shorts-sleepy-13","file":f"shorts/sleepy_{sid.split('-')[1]}_andersen_{s}.mp4","publish_after":pa,
      "link_title_contains":"Hans Christian Andersen: The Storyteller","title":title,"description":desc,"tags":base+tags,"hook":hook,"source":src,"format":"anim-v3","done":False})
for x in q:
    if x['id'] in ('lamplight-37','lamplight-38','lamplight-39'): x['format']='anim-v3'
json.dump(q,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
c='/home/claude/smalik-x-poster/ytq/comments.json'; cm=json.load(open(c))
if not any(x.get('title_contains')=="Hans Christian Andersen: The Storyteller" for x in cm):
    cm.append({"channel":"sleepy","title_contains":"Hans Christian Andersen: The Storyteller","go_live":"2026-12-23T00:00:00Z",
      "text":"Welcome, and goodnight. 🌙 When Hans Christian Andersen left Odense at fourteen, a fortune teller told his mother that one day the whole town would be lit up in his honour. Forty eight years later, it was. Which of his fairy tales did you grow up with? And who should The Sleepy Biographer tell next?","done":False})
json.dump(cm,open(c,'w'),indent=2,ensure_ascii=False); open(c,'a').write('\n')
print('queued')
