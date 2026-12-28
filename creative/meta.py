"""Titles, descriptions, dates of the creative Shorts -> adds them to ytq/shorts.json (safe to run again; keeps posted ones)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
Q = ROOT / "ytq/shorts.json"
A, B = "T01:30:00Z", "T19:30:00Z"   # A = 8:30 PM New York the evening before, B = 7:30 PM London / 2:30 PM New York
# 28 Dec 2026, his plan: 29 Dec to 4 Jan both daily Shorts of each channel are creative ones; the cut Shorts are the reserve.
S = [  # date, id, long video (part of its title), title, what the Short is about, tags
("2026-12-29"+A,"sleepy-c01-bookdoor","Charles Dickens","Charles Dickens Had a Secret Door Made of Fake Books","When Dickens moved into Tavistock House in 1851, he hid a door behind painted book spines and made up every title himself.",["charles dickens","fake books","secret door","tavistock house","book lover"]),
("2027-01-01"+A,"sleepy-c14-twobirthdays","George Washington: The Quiet Farmer","Why George Washington Had Two Birthdays","In 1752 Britain and its colonies skipped 11 days and moved New Year's Day. Washington's birthday moved with them.",["george washington","new year","gregorian calendar","1752","lost days"]),
("2026-12-28"+B,"sleepy-c07-prism","Isaac Newton","The Rainbow Newton Found in a Beam of Light","Two prisms, one dark room, and the test that showed the colours were in the light all along.",["isaac newton","prism","rainbow","light experiment","history of science"]),
("2027-01-04"+A,"sleepy-c09-overture","Mozart: The Boy Who Heard Music","Mozart Wrote This Overture the Night Before","Prague, 1787: punch, fairy tales and an overture due by morning. The story comes from Constanze's own account, and part of it may be legend.",["mozart","don giovanni","constanze mozart","prague","overture"]),
("2026-12-30"+A,"sleepy-c02-ring","Elizabeth I","The Secret Portrait Inside Elizabeth I's Ring","The Chequers Ring opens like a locket. One face is Elizabeth. The other is traditionally said to be her mother, Anne Boleyn, but nobody can prove it.",["elizabeth i","anne boleyn","chequers ring","tudor","queen elizabeth"]),
("2026-12-31"+A,"sleepy-c08-watch","Marie Antoinette","The Watch Marie Antoinette Never Saw","Ordered around 1783 with no limit on time or money, Breguet's No. 160 was finished in 1827, after both the queen and its maker had died.",["marie antoinette","breguet","watchmaking","pocket watch","versailles"]),
("2026-12-29"+B,"sleepy-c04-giftbag","Charles Darwin: The Quiet Voyage","Who Returned Darwin's Lost Notebooks?","Two notebooks missing for more than twenty years came back to Cambridge University Library in 2022, in a pink gift bag.",["charles darwin","tree of life","cambridge library","lost notebooks","i think"]),
("2027-01-10"+B,"sleepy-c12-moon","Galileo: The Man Who Looked Up","How Galileo Measured a Mountain on the Moon","Points of light in the dark part of the Moon, a sunrise on Earth, and one triangle.",["galileo","moon mountains","telescope","astronomy history","sidereus nuncius"]),
("2026-12-30"+B,"sleepy-c06-sixty","Beethoven: Music Out of Silence","Beethoven Counted 60 Beans for Every Coffee","A visitor to Beethoven's rooms remembered the exact number, and that the beans were often counted out one by one.",["beethoven","coffee","sixty beans","composer habits","classical music"]),
("2027-01-01"+B,"sleepy-c05-scissors","Hans Christian Andersen: The Storyteller","Andersen Cut Paper While Telling Stories","Hans Christian Andersen folded, snipped and talked, and only at the end did he unfold what he had made.",["hans christian andersen","papercut","paper cutting art","fairy tales","storytelling"]),
("2027-01-09"+B,"sleepy-c13-foursights","Shackleton's Endurance: Ice, Patience","4 Glimpses of the Sun Saved Shackleton's Men","April 1916: Frank Worsley steered a lifeboat 800 miles to South Georgia with only four good sights of the sun.",["shackleton","frank worsley","james caird","navigation","south georgia"]),
("2026-12-31"+B,"sleepy-c11-hat","Abraham Lincoln","What Lincoln Kept Inside His Hat","Letters, notes and private papers: the tall hat was also a filing cabinet.",["abraham lincoln","stovepipe hat","american history","lincoln facts","presidents"]),
("2027-01-03"+A,"sleepy-c10-diary","Queen Victoria","Who Burned Queen Victoria's Diary?","Victoria wrote for 69 years. Her daughter Beatrice copied the journals, left things out, and destroyed most of the originals.",["queen victoria","princess beatrice","royal diary","journals","british history"]),
("2027-01-02"+A,"sleepy-c03-mirror","Leonardo","Can You Read Leonardo's Mirror Writing?","Right to left, every letter backwards. The likely reason is much simpler than a secret code.",["leonardo da vinci","mirror writing","left handed","notebooks","renaissance"]),
("2026-12-29"+A,"lamplight-c01-twoboats","Exodus: Moses and the Sea","Two Boats in the Bible Share One Rare Word","Noah's ark and the basket of baby Moses are both called a tevah in Hebrew, and nothing else in the Bible is.",["moses","noahs ark","tevah","hebrew word","exodus"]),
("2026-12-29"+B,"lamplight-c04-stars","Book of Genesis","Count the Stars: The Night Abram Believed","Genesis 15: an old man with no children is taken outside and told to look up.",["abraham","genesis 15","stars","promise","bible night"]),
("2026-12-31"+A,"lamplight-c03-goliath","The Life of David","How Tall Was Goliath? The Oldest Copies Disagree","Six cubits and a span, or four? The Dead Sea Scrolls and the old Greek Bible give a smaller number than most Bibles.",["david and goliath","goliath height","dead sea scrolls","1 samuel 17","bible facts"]),
("2027-01-04"+A,"lamplight-c13-276","The Book of Acts for Sleep","276 People on Paul's Ship. How Many Lived?","Acts 27: fourteen nights of storm, one promise, and a number worth counting twice.",["apostle paul","acts 27","shipwreck","malta","book of acts"]),
("2026-12-30"+A,"lamplight-c08-esther","Ruth and Esther","The Bible Book That Never Says God","167 verses in Hebrew without His name, and a king who can't sleep on exactly the right night.",["esther","book of esther","mordecai","hidden god","bible facts"]),
("2026-12-30"+B,"lamplight-c09-elijah","Elijah and Elisha","When Elijah Said \"Enough,\" God Let Him Sleep","1 Kings 19: warm bread, a jar of water, and a second nap before the long road.",["elijah","1 kings 19","rest","broom tree","bible encouragement"]),
("2027-01-01"+A,"lamplight-c02-selah","The Psalms for Sleep","Selah: The Bible Word Nobody Can Translate","It appears 71 times in the Psalms. Nobody knows for certain what it meant, but it still works.",["selah","psalms","hebrew word","psalm 46","breathe"]),
("2027-01-09"+B,"lamplight-c15-sand","The Gospel of John for Sleep","What Did Jesus Write in the Dust?","John 8 shows Jesus writing on the ground, twice, and never says what it was. Some of the oldest copies don't include the scene.",["jesus writing","john 8","first stone","gospel of john","bible mystery"]),
("2026-12-28"+B,"lamplight-c11-temple","Solomon for Sleep","Solomon's Temple Was About as Big as a Tennis Court","Sixty cubits by twenty, cedar and gold, and one dark room shaped like a cube (1 Kings 6 and 8).",["solomons temple","holy of holies","1 kings 6","cubits","bible history"]),
("2027-01-01"+B,"lamplight-c05-mustard","The Parables of Jesus for Sleep","This Dot Grows Taller Than You: The Mustard Seed","A seed of one to three millimetres, and a plant that can pass ten feet beside the Jordan.",["mustard seed","parables of jesus","kingdom of god","matthew 13","bible plants"]),
("2027-01-10"+B,"lamplight-c14-robe","Fall Asleep to the Story of Samuel","Hannah Had to Guess Her Son's Size Every Year","1 Samuel 2:19: a little robe, made new each year for a boy who lived far from home.",["hannah","samuel","1 samuel 2","mothers in the bible","little robe"]),
("2027-01-03"+A,"lamplight-c06-coat","Story of Joseph","Joseph's Coat May Not Have Been Colorful","The Hebrew is ketonet passim, and nobody is certain what passim means. One other person in the Bible wears one.",["joseph","coat of many colors","ketonet passim","genesis 37","hebrew bible"]),
("2027-01-02"+A,"lamplight-c10-swords","Isaiah for Sleep","The Bible Verse Outside the United Nations","\"They will beat their swords into plowshares\" (Isaiah 2:4), and the bronze man given in 1959 whose hammer is still in the air.",["isaiah","swords into plowshares","united nations","peace","isaiah 2"]),
("2026-12-31"+B,"lamplight-c07-daniel","Daniel in Babylon","Daniel Was an Old Man in the Lions' Den","Taken as a boy around 605 BC, thrown to the lions after 539. The famous scene is not about a young hero.",["daniel","lions den","babylon","daniel 6","bible facts"]),
("2027-01-02"+B,"sleepy-c15-pins","Jane Austen: A Quiet Life","Jane Austen Edited Her Novel With Pins","Around 1804 her pages were full, so new passages went on cut pieces of paper, pinned into the manuscript of The Watsons.",["jane austen","the watsons","manuscript","writing process","pins"]),
("2027-01-03"+B,"sleepy-c16-clock","Henry VIII","Why Henry VIII's Clock Shows the Tide","The Hampton Court clock of 1540: the hour, the month, the moon, the zodiac, and high water at London Bridge.",["henry viii","hampton court","astronomical clock","london bridge","tudor"]),
("2027-01-03"+B,"lamplight-c16-ears","Jacob","Isaac Heard the Lie and Blessed Him Anyway","Genesis 27: touch, taste and smell were fooled. Only his ears knew.",["jacob and esau","isaac","genesis 27","blessing","bible story"]),
("2027-01-28"+B,"lamplight-c17-magi","The First Christmas","How Many Wise Men? The Bible Never Says Three","Matthew 2 names three gifts, not three men. Old paintings show two, or four, and one tradition says twelve.",["three wise men","magi","matthew 2","epiphany","christmas story"]),
]
# each line above keeps its place: the feed branch number comes from the order
S.append(("2027-01-02"+B,"lamplight-c18-babel","Book of Genesis","The Tower of Babel Was Glued With Tar","Genesis 11: bricks, tar, one shared language, and a morning when nobody understood the word for brick.",["tower of babel","genesis 11","languages","babel","bible story"]))
END = {"sleepy": "Watch the full bedtime biography, told slowly and calmly: {LONG_URL}\n\nSubscribe and turn on the notification bell for new bedtime biographies.\n\nIllustrated and animated by us for this story. Narration is AI-generated; the story is based on historical sources.\n\n#History #SleepStory #Shorts",
       "lamplight": "Listen to the whole story, told slowly for sleep: {LONG_URL}\n\nSubscribe and turn on the notification bell for new Bible stories.\n\nIllustrated and animated by us for this story. Scripture is based on the World English Bible. Narration is AI-generated.\n\n#BibleStories #Bible #Shorts"}
BASE = {"sleepy": ["biography", "history facts", "the sleepy biographer", "sleep story"], "lamplight": ["bible stories", "bible facts", "lamplight scripture", "bible for sleep"]}
def main():
    q = json.loads(Q.read_text()); have = {i["id"]: i for i in q}
    for date, id_, long_, title, about, tags in S:
        ch = id_.split("-")[0]; assert len(title) <= 88, title
        old = have.get(id_)
        if old and old.get("video_id"):
            continue
        part = [x for x in S if x[1].startswith(ch)].index((date, id_, long_, title, about, tags)) // 5 + 1
        it = {"id": id_, "channel": ch, "early": True, "branch": f"feed-shorts-creative-{ch}-{part}", "file": f"shorts/{id_}.mp4",
              "publish_after": date, "link_title_contains": long_, "title": title,
              "description": about + "\n\n" + END[ch], "tags": tags + [b for b in BASE[ch] if b not in tags],
              "hook": title, "source": "creative/" + id_, "format": "anim-v3", "done": False}
        if old: old.clear(); old.update(it)
        else: q.append(it)
    for i in q:  # the cut Shorts wait in reserve: used on a day with no creative Short, or if one fails to go public
        if i["channel"] in ("sleepy", "lamplight") and not i.get("early") and not i.get("done"):
            i["reserve"] = True
    Q.write_text(json.dumps(q, indent=2, ensure_ascii=False) + "\n")
    print(sum(1 for i in q if i.get("early")), "creative Shorts in the queue")
if __name__ == "__main__":
    main()
