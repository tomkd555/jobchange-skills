# Spoken style of an answer script (spoken-style)

The rules by which the script procedure (`references/procedure-interview-scripts.md`) turns the points of a memo into lines to say, and the table of wording that `scripts/validate_script.py` checks in a script. The heading `## Wording the script checks` and the columns of its table are fixed, because `scripts/interview_catalog.py` reads them.

A script is text for the ear. It is written the way the user will say it, and the user says it aloud before it counts as done.

## The register of an interview

An interview answer sits between two things that both sound wrong.

- **Text written for the eye.** A script that is read out in the written style is what sounds bad, and a script written in the spoken style is fine [miyamoto-speech]. Writing can be read again and speech is heard once, so the words of speech are chosen to be understood by ear [bunka-comm].
- **Casual speech.** An interview is spoken, and the speech keeps to 「〜です。」「〜ます。」 [isg-ng]. A person who is unsure of 敬語 keeps every sentence in です・ます at least [ma-manner].

The script is therefore in です・ます, with the humble verbs for the user's own actions used in moderation, with words that are plain to the ear, and in short sentences.

Three limits of the reading apply to this file.

- Most lists of written and spoken word pairs were written to teach writing. They establish which form is the written one and which is the spoken one. They do not all state that the written form must not be said in an interview.
- No fetched source measures the speaking rate of interview answers, and no source gives a limit of characters per sentence for speech.
- Some pages are written for new graduates. The Sources table marks them. Their rules on wording agree with the pages for job changers where both exist.

## From a memo to lines

The memo holds points: fragments, bullet lines and notes. The script holds sentences. The conversion adds the words that make a sentence and nothing that makes a fact.

| The conversion adds | The conversion never adds |
|---|---|
| Particles, the subject 「私は」, the predicate that a fragment lacks | A figure, a date, a period, a count |
| The polite ending and the humble form of the user's own verb | A name: a company, a product, a tool, a person, a qualification |
| A connective between two sentences | An event, an action or a result that the memo does not hold |
| The words that announce the order: 「理由は 2 つあります」「1 つ目は」 | An evaluation of the user: a strength, a trait, a degree such as 大きく or 高い |
| The spoken form of a written word, by the tables below | A feeling, a motive or a wish that the memo does not hold |
| The opening that takes up the question and the closing that returns to the conclusion | A reason that links two facts which the memo leaves unlinked |

An item of the right column enters a script in two ways. It is quoted from the user's documents and records (`references/procedure-interview-scripts.md`, Step 1). Otherwise it is asked of the user (Step 4). `scripts/validate_script.py` compares the figures, the Latin words, the katakana words and the names of the script with the memo.

The conversion runs in this order.

1. **The conclusion first.** The first sentence answers the question. The reasons and the concrete content follow [bunka-comm, rn-teiban, hw-point]. The order of the elements of the template (`references/interview-question-templates.md`) already puts the conclusion first.
2. **One point, one sentence.** One sentence carries one point, and a sentence does not hold several pairs of subject and predicate [bunka-koyo]. A point that holds two facts becomes two sentences.
3. **Short sentences.** A long sentence is cut where its clauses are joined, and the parts are tied with a connective. The needed information stays [bunka-comm]. People whose talk is hard to follow chain clauses with 「なので〜」「ですが〜」「でして〜」 in place of connectives [doda-talk]. Spontaneous Japanese runs on in this way, clause after clause without a sentence end [ninjal-clause]. The script takes the words and the endings of speech and leaves out the run-on chain.
4. **The predicate early.** A long modifier before the noun pushes the predicate back. The sentence states the predicate first and gives the detail in the next sentence [tk-pred].
5. **Words for the ear.** Words of Chinese origin with the same sound as another word are replaced by plain Japanese words, and a double negative is avoided [bunka-comm]. A word of the user's trade stays as the user wrote it. In-house terms and jargon that a listener outside the workplace cannot follow are named to the user [mynavi-renshu].
6. **The user's figures as they are.** A figure gives an answer its weight [en-shibo]. The script keeps each figure in the form of the memo. No fetched source gives a rule for rounding figures in speech, so the script rounds nothing.
7. **The order announced.** With two reasons or more, the script states the count and goes through them: 「理由は 2 つあります。1 つ目は〜」 [isg-kotoba, doda-talk, bunka-comm].
8. **The end.** The answer ends by returning to the conclusion, and this tells the interviewer that the answer is over [isg-len]. 「以上です」 is no default ending. The one page that treats it advises against routine use and allows it after a long answer, after a list of several items and after the last word of the interview [isg-ijou].
9. **Varied endings.** A run of 「〜です。」 or 「〜でした。」 sounds monotonous [miyamoto-speech, junten-speech]. The script varies the endings: 〜です, 〜ます, 〜ました, 〜と考えています, 〜しております. `scripts/validate_script.py` reports three sentences in a row with the same ending.
10. **No fillers in the text.** No guide advises writing 「えー」「あのー」 into an answer, and the script holds none. In delivery, a few are no fault. Guides differ between none and a few [ma-manner, isg-ng], and research finds fillers in spontaneous speech and seldom in read speech [ninjal-filler]. A pause, or an opening such as 「はい」, takes the place of a filler [shinsotsu-filler].
11. **No visual devices.** Punctuation, brackets and symbols are devices of writing for the eye [bunka-comm]. The lines under 台本 hold no brackets, slashes, arrows, colons or lists. What a bracket held is said in words or left out.

Replacing word by word is not enough. A phrase built of nouns is recast as a clause, and one sentence is divided into several [mogami-2].

## Written forms and what to say

| Written form | Said in an interview | Basis |
|---|---|---|
| 貴社 | 御社 | 貴社 is written and 御社 is said [ra-onsha, ma-manner] |
| 弊社, 当社 for the user's own employer | 現職, 勤務先, 前職, 以前の勤務先 | There is no call for a humble word for one's own employer in an interview [ra-onsha] |
| 〜である, 〜であろう, 〜であった | 〜です, 〜でしょう, 〜でした | である is a style of writing only [bunka-koyo] |
| 〜だ, 〜と思う, 〜だった | 〜です, 〜と思います, 〜でした | Plain endings are not used in an interview [ma-manner] |
| 〜し、 〜であり、 〜しておらず、 〜せずに、 | 〜して、 〜で、 〜していなくて、 〜しないで、 | The stem form that joins clauses is the written one [mit-kakikotoba] |
| したがって, よって, ゆえに | ですので, そのため | The written partners of だから [ninjal-register]. ですので and そのため replace なので in an interview [isg-ng] |
| 及び, 並びに | 〜と〜 | [bunka-koyo] |
| 又は, 若しくは | 〜か〜 | [bunka-koyo] |
| 〜のごとく, 〜しつつも | 〜のように, 〜しながらも | Literary forms are put into everyday words [bunka-koyo] |
| 進捗する | はかどる, 順調に進む | [bunka-koyo] |
| 早急に | できるだけ早く | [dia-speech] |
| 〜を巡る諸問題 | 〜についてのさまざまな問題 | [dia-speech] |
| 環境を整備する | 環境をととのえる, 環境をつくる | [dia-speech] |

しかし is written by the lists of register [ninjal-register] and is also among the connectives advised for business talk [doda-talk]. The script uses しかし, 一方で and ですが between sentences.

The fetched sources give no pair for 約 and およそ, for 等 and など, for 行う and する, or for 〜において and 〜で. The script procedure applies rule 5 to these words and cites no source for them.

## Casual forms and what to say

| Casual form | Said in an interview | Basis |
|---|---|---|
| 僕, 俺, 自分 for the first person | わたし, わたくし | [bunka-keigo, tw-keigo, ma-keigo] |
| お父さん, お母さん, 旦那, 嫁 | 父, 母, 夫, 妻 | [bunka-keigo, ma-keigo] |
| なので, だから at the start of a sentence | ですので, そのため | [isg-ng] |
| でも, だけど, 〜けど | ですが, しかし | [mit-kakikotoba, crex-es] |
| すごく, めっちゃ | 非常に, とても, 大変 | [ma-keigo, tw-keigo, crex-es] |
| やっぱり, やっぱ | やはり | [crex-es] |
| ちゃんと | きちんと, 正しく | [mit-kakikotoba, crex-es] |
| ちょっと | 少し | [crex-es] |
| たぶん | おそらく | [crex-es] |
| とりあえず | まず | [crex-es, type-manner] |
| いろんな | さまざまな, いろいろな | [crex-es] |
| 〜とか | 〜や〜, 〜など | [crex-es, isg-kotoba] |
| 〜じゃない | 〜ではありません | [crex-es] |
| 〜みたいな, そんな感じ | 〜のような, or the thing itself | Vague wording is avoided [tw-keigo, isg-kotoba] |
| 見れる, 来れる, 食べれない | 見られる, 来られる, 食べられない | ら抜き言葉 is not accepted in formal settings [bunka-ranuki, bunka-yoron] |
| 〜てる, 〜んで | 〜ている, 〜ので | Sound reductions are features of speech [miyamoto-speech]. No fetched guide names 〜てる for interviews. The script writes the full form |
| こういうところ, それ | The noun itself | A concrete noun is used when pointing at something [ma-manner] |
| やらされていた | The action with the user as its subject | Listed among the words to avoid [type-manner] |

## 敬語

- **The user's own actions.** The verbs 参る, 申す, いたす and おる state one's own actions politely toward the listener [bunka-keigo]: 〜と申します, 〜しております, 〜いたしました. The interviewer's actions take the respectful form, and the user's own take the humble or the polite form according to the context [tw-keigo].
- **Moderation.** More 敬語 is not more polite [bunka-keigo]. The script uses the humble verbs at the opening, at the closing and where the user speaks of the application, and plain です・ます elsewhere. No fetched source gives a ratio.
- **The user's side is not raised.** The user, the family and the people of the user's own company take no respectful form [bunka-keigo]. A superior is 「部長の田中」 [bunka-keigo].
- **〜させていただく.** It fits when the action is done with the permission of the other side and the speaker gains from it [bunka-keigo]. Elsewhere the script writes 〜いたします or 〜しました: 「チームリーダーをしております」「応募しました」 [tw-keigo].
- **二重敬語.** One word takes one form of the same kind: おっしゃる for おっしゃられる, 御社 for 御社様 [bunka-keigo, tw-keigo, ra-onsha].
- **〜になります.** It states a change or a result: 「営業職に就いて 5 年になります」. A thing that does not change takes です: 「履歴書です」 [tw-keigo].
- **さ入れ言葉.** 休ませていただきます, for 休まさせていただきます [bunka-yoron].
- **Safer wording.** 承知しました for 了解しました and わかりました, 問題ありません for 大丈夫です, 申し訳ございません for すみません. The guide words these as the safer choice, and it does not call the others wrong [tw-keigo].
- **〜と思います.** One agency reads it as weak and advises 〜と考えております [kotora-keigo]. Model answers of the large sites use both. The script uses 〜と考えています for what the user has decided and keeps 〜と思います for what the user supposes.
- **クッション言葉.** A question or a request opens with 「差し支えなければ」「恐れ入りますが」 [tw-keigo]. The script uses them in the reverse questions and not in answers.

## Length

- **The rate.** A person says 250 to 300 characters in one minute [mynavi-shibo, rh-common]. Guides plan on about 300 characters a minute [ma-teiban, ma-1min, isg-len], and the same figure is given for a talk that the listener cannot interrupt [gendai-voice, junten-speech]. These are planning figures. News reading by announcers was measured at 260 to 280 characters a minute in the late 1940s and at about 400 in the 1990s [hirata-nhk], and news reading is no conversation.
- **The length of a script.** `scripts/validate_script.py` counts the characters under 台本 without spaces and compares them with 250 to 300 characters a minute for the `seconds` of the record: 250 to 300 for 60 seconds, 375 to 450 for 90 seconds. The second range is the one the notes of the preparation for one posting use (`references/procedure-episodes.md`, Part 3).
- **The length of an answer.** One answer takes about a minute [ma-teiban, isg-len]. A practice guide gives a minute for the self-introduction and 30 seconds to 2 minutes for the other questions [mynavi-renshu]. The template of each question gives its own length (`references/interview-question-templates.md`).
- **Inside one minute.** One guide divides a minute into 10 seconds for the conclusion, 40 for the detail and the grounds, and 10 for the summary [doda-talk].
- **The sentence.** The guidance for official documents names 50 to 60 characters as the length at which to ask whether a sentence has become hard to read [bunka-koyo]. It is a figure for writing. `scripts/validate_script.py` reports a sentence of more than 60 characters as a warning, and a spoken sentence is better shorter than that [tk-short].
- **Slower than usual.** Nerves make a speaker fast, and guides advise speaking more slowly than usual [ma-manner, ra-talk]. A script at the upper end of its range leaves no room for this.

## The script is not memorised

- **What memorising does.** An answer memorised word for word comes out flat and recited, breaks when the question is worded another way or a follow-up comes, and can leave the speaker blank when one word is lost [ma-renshu, mynavi-renshu, ra-talk, type-bou]. Interviewers do not look for textbook answers, and a person who halts while speaking in their own words is what they expect [ra-talk].
- **What the guides advise.** Write the answer out and say it aloud, time it, record it and listen, and then keep the points and the flow in place of the sentences. The wording may change each time [ra-talk, type-bou, mynavi-renshu].
- **What the script file holds for this.** 台本 is the full text for saying aloud and timing. 要点 is the cue lines that the user keeps: one line for each element, seven lines at most. 追加で聞かれたら holds what was cut from 台本 and what a follow-up question would reach.
- **A web interview.** A full script on the screen is advised against, because the eyes drop and the voice turns flat. A note of keywords beside the camera is accepted [mynavi-web, type-web]. The cue lines are that note.
- **A survey of selectors.** In one survey of people who select candidates, 82% had found candidates hard to tell apart in the past year. Among the reasons, 41% named interview answers that seemed like prepared model answers, and 57% named a 志望動機 or 自己PR whose structure seemed like a template [smarthr]. The survey asked for the impression. It did not establish whether candidates had used generative AI.

## Wording the script checks

`scripts/validate_script.py` searches the lines under 台本 and 追加で聞かれたら for the expressions below. An `ERROR` fails the validation. A `WARN` is shown to the user, who decides. The table holds the forms that an expression can find without reading the sentence. The other rules of this file are applied by the script procedure when it writes.

| Avoid | Say instead | Expression | Level | Basis |
|---|---|---|---|---|
| 貴社 | 御社 | `貴社` | ERROR | [ra-onsha] |
| 御社様 | 御社 | `御社様` | ERROR | [ra-onsha] |
| 僕、俺 | わたし、わたくし | `僕\|俺` | ERROR | [bunka-keigo, tw-keigo] |
| 弊社、当社 | 現職、前職（応募先は御社） | `弊社\|当社` | WARN | [ra-onsha, tw-keigo] |
| 自分は | わたしは | `自分(?:は\|的に)` | WARN | [tw-keigo, ma-keigo] |
| である | です | `である` | WARN | [bunka-koyo] |
| したがって、よって、ゆえに | ですので、そのため | `(?<!に)したがって\|(?:^\|[。、])よって\|ゆえに` | WARN | [ninjal-register, isg-ng] |
| 及び、並びに | 〜と〜 | `(?:及び\|および)(?!ま[すしせ])\|並びに\|ならびに` | WARN | [bunka-koyo] |
| 又は、若しくは | 〜か〜 | `又は\|若しくは\|もしくは` | WARN | [bunka-koyo] |
| 文頭のなので、だから | ですので、そのため | `(?:^\|。)(?:なので\|だから)` | WARN | [isg-ng] |
| 文頭のでも、だけど | ですが、しかし | `(?:^\|。)(?:でも\|だけど)` | WARN | [mit-kakikotoba, crex-es] |
| すごく、めっちゃ | 非常に、とても | `すごく\|めっちゃ` | WARN | [ma-keigo, tw-keigo] |
| やっぱり、やっぱ | やはり | `やっぱ` | WARN | [crex-es] |
| ちゃんと | きちんと | `ちゃんと` | WARN | [crex-es] |
| ちょっと | 少し | `ちょっと` | WARN | [crex-es] |
| たぶん | おそらく | `たぶん\|多分` | WARN | [crex-es] |
| とりあえず | まず | `とりあえず` | WARN | [crex-es, type-manner] |
| いろんな | さまざまな、いろいろな | `いろんな` | WARN | [crex-es] |
| 〜とか | 〜や〜、〜など | `(?<![何んこ])とか(?![かけらく])` | WARN | [crex-es, isg-kotoba] |
| 〜じゃない | 〜ではありません | `じゃ(?:ない\|なく\|なかっ\|ありません)` | WARN | [crex-es] |
| 〜みたいな | 〜のような | `(?<![てで])みたい(?:な\|に\|で)` | WARN | [tw-keigo, isg-kotoba] |
| ら抜き言葉 | 見られる、来られる、出られる、食べられる、考えられる | `(?:見\|来\|出\|食べ\|考え\|決め\|受け\|続け\|起き)れ(?:る\|ます\|ない\|ません\|た\|まし)` | WARN | [bunka-ranuki, bunka-yoron] |
| さ入れ言葉 | 〜ませていただきます、〜らせていただきます | `[まらわ]させて(?:いただ\|くださ)` | WARN | [bunka-yoron] |
| 〜させていただく | 〜いたします、〜しました（許可を受けて行う場合を除く） | `させていただ` | WARN | [bunka-keigo, tw-keigo] |
| 了解しました | 承知しました | `了解(?:しました\|です\|いたしました)` | WARN | [tw-keigo] |
| 大丈夫です | 問題ありません | `大丈夫です` | WARN | [tw-keigo] |
| すみません、ごめんなさい | 申し訳ございません | `すみません\|すいません\|ごめんなさい` | WARN | [tw-keigo] |
| えー、あのー、えっと | 台本には書かず、間を取る | `えー\|あのー\|えっと\|えーと` | WARN | [ma-manner, isg-ng, shinsotsu-filler] |

Beside the table, `scripts/validate_script.py` checks the form of the lines (`references/interview-script-format.md`, Validation): a plain ending such as 〜だ or 〜である is an error, a sentence that does not end in です・ます is a warning, and so are a symbol that cannot be said, a sentence of more than 60 characters, three sentences in a row with the same ending, and a length outside the range of the record.

## Sources

Read on 2026-12-13. A date is the latest one the page shows. `(metadata)` marks a date that the page carries in its metadata only. `新卒` in the publisher column marks a page written for new graduates.

No page of NHK that states its rules for broadcast scripts could be fetched. The pages for applicants of doda and of Indeed could not be fetched either. Nothing here rests on them. Of the three columns of 東洋経済オンライン, the free part was read.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| miyamoto-speech | 『常葉大学短期大学部紀要』45, pp.43-55 (宮本淳子; author is also a radio presenter) | 「話し言葉」を用いた原稿作成によるスピーチ教育の有効性 ～「ん」系変化に注目して～ | 2014-12-28 | https://tokoha-u.repo.nii.ac.jp/record/127/files/45_5miyamoto43-55.pdf |
| bunka-comm | 文化審議会国語分科会 (文化庁) | 分かり合うための言語コミュニケーション（報告） | 2018-03-02 | https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/__icsFiles/afieldfile/2018/04/09/a1401904_01.pdf |
| isg-ng | インターンシップガイド (新卒; futurelabo) | 面接で話し言葉はNG？無意識に使いがちな話し言葉や対策方法を紹介！ | 2021-09-14 | https://internshipguide.jp/columns/view/mensetsu-hanashikotoba-NG |
| ma-manner | マイナビ転職エージェント | 面接時の言葉遣い・受け答え・話し方のマナー | 2026-01-08 | https://mynavi-agent.jp/knowledge/interview/1516.html |
| rn-teiban | リクナビNEXT | 面接で聞かれる6つの質問。回答例と面接担当者のアドバイスを紹介 | 2026-07-01 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/ |
| hw-point | 厚生労働省 山形労働局・ハローワーク | 表題なしの面接ポイント資料（PDF, 2ページ。冒頭「選考において、面接は大変重要です。以下のポイントを押さえて臨みましょう」） | undated page | https://jsite.mhlw.go.jp/yamagata-hellowork/content/contents/002148443.pdf |
| bunka-koyo | 文化審議会 (文化庁) | 公用文作成の考え方（建議）（付）「公用文作成の考え方（文化審議会建議）」解説 | 2022-01-07 | https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93731901_01.pdf |
| doda-talk | まいにちdoda (パーソルキャリア) | 話し方のコツとは？誰でも身に着けられるポイントやトレーニング方法について解説 | 2026-06-18 | https://mainichi.doda.jp/article/2606182 |
| ninjal-clause | 科学研究費助成事業 研究成果報告書 (丸山岳彦, 国立国語研究所) 課題番号24520523 | 自発的な話し言葉に見られる節連鎖構造の研究 | 2016-06-14 | https://kaken.nii.ac.jp/file/KAKENHI-PROJECT-24520523/24520523seika.pdf |
| tk-pred | 東洋経済オンライン (松本和也; free part only) | 英語を意識して述語を早く言おう こうすれば文は短くできる | 2019-07-19 | https://toyokeizai.net/articles/-/568677 |
| mynavi-renshu | マイナビ転職 | 面接練習は必要？一人でできる面接対策のやり方を解説 | 2025-10-29 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/03/ |
| en-shibo | エン転職 | 面接の志望動機は何を話せばいい？コツや回答例、文字数などを解説！ | undated page | https://employment.en-japan.com/tenshoku-daijiten/10111/ |
| isg-kotoba | インターンシップガイド (新卒) | 面接での言葉遣いや話し方のポイント！好印象を持ってもらうために | 2020-05-21 | https://internshipguide.jp/columns/view/mensetsu-kotobatsukai |
| isg-len | インターンシップガイド (新卒) | 長すぎも短すぎもダメ？面接での適切な質問回答時間とは | 2021-11-19 | https://internshipguide.jp/columns/view/interview-answer-length |
| isg-ijou | インターンシップガイド (新卒) | 面接の回答後に「以上です」は印象が悪い？避けるべき理由と使ってもいい場面を解説 | 2022-11-11 | https://internshipguide.jp/columns/view/mensetsu-ijoudesu |
| junten-speech | 順天中学校・高等学校 (en.junten.ed.jp) | ２分間スピーチの原稿の書き方 | undated page | https://en.junten.ed.jp/contents/wp-content/uploads/2000/10/ff85fcad9ebb470de56f11961f41d950.pdf |
| ninjal-filler | 国立国語研究所『言語資源活用ワークショップ発表論文集』3, pp.578-585 (渡辺美知子・是松優作) | 『日本語話し言葉コーパス（CSJ）』模擬講演における節頭フィラーの特徴 | 2018 | https://repository.ninjal.ac.jp/record/1708/files/LRW-2018-61-P-4-12.pdf |
| shinsotsu-filler | マイナビ新卒紹介 (新卒) | 面接で「えっと」の代わりになる言葉は？言い換え7選＆練習法 | 2026-05-19 (metadata) | https://shinsotsu.mynavi-agent.jp/knowhow/article/qa2-16/ |
| mogami-2 | 跡見学園女子大学『コミュニケーション文化』2, pp.43-60 (最上勝也) | 放送標準語の成立とその背景（２）～戦中から戦後のラジオ時代～ | 2008-03 | https://atomi.repo.nii.ac.jp/record/1216/files/atomi-KJ00006031865.pdf |
| ra-onsha | リクルートエージェント | 御社と貴社の違いは？ 面接やメールでどのように使い分けたらいい？ | 2024-03-26 | https://www.r-agent.com/guide/rirekisho/11991/ |
| mit-kakikotoba | MIT (web.mit.edu/kakikotoba; handout by Masami Ikeda-Lamm per PDF metadata) | 話し言葉と書き言葉 (配布資料) | undated page | https://web.mit.edu/kakikotoba/Rules%20for%20Writing%20%20copy.pdf |
| ninjal-register | 言語処理学会 第22回年次大会 発表論文集 (authors: 柏野和佳子ほか, 国立国語研究所 / 国際交流基金) | 学術的文章作成時に留意すべき「書き言葉的」「話し言葉的」な語の文献調査 | 2016-03 | https://anlp.jp/proceedings/annual_meeting/2016/pdf_dir/P18-1.pdf |
| dia-speech | ダイヤモンド・オンライン (book digest of 佐々木繁範『スピーチの教科書』) | スピーチで不評を買う残念な会社員が知るべき「言葉磨き」の秘訣とは？ | 2023-03-18 | https://diamond.jp/articles/-/317134 |
| bunka-keigo | 文化審議会 (文化庁) | 敬語の指針（答申） | 2007-02-02 | https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf |
| tw-keigo | タウンワークマガジン (リクルート; 転職・アルバイト両方) | 面接で間違えやすい敬語・言葉遣い・受け答え一覧 | 2026-09-24 | https://townwork.net/magazine/?p=90394 |
| ma-keigo | マイナビ転職エージェント | 【面接で使う敬語一覧】間違えやすい5つのフレーズと印象アップのポイント | 2026-01-08 | https://mynavi-agent.jp/knowledge/interview/1495.html |
| crex-es | 就活比較なび (CREX; 新卒, ES writing) | エントリーシートの話し言葉は評価ダウン！正しい書き言葉への言い換え例10選 | 2025-11-29 | https://crexgroup.com/ja/shukatsu/self-pr-es/entry-sheet-spoken-written-tips/ |
| type-manner | type転職 (キャリアデザインセンター) | 面接マナーを徹底解説！身だしなみや服装、タブーリストも紹介【面接対策パーフェクトガイド】 | 2025-01-17 (metadata) | https://type.jp/tensyoku-knowhow/technique/interview/basic-manners/ |
| bunka-ranuki | 第20期国語審議会 (文化庁サイト) | 新しい時代に応じた国語施策について（審議経過報告）— Ⅰ 言葉遣いに関すること (語彙・語法等の問題) | 1995-11-08 | https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kakuki/20/tosin03/09.html |
| bunka-yoron | 文化庁 | 令和2年度「国語に関する世論調査」の結果の概要 | 2021-09-24 | https://www.bunka.go.jp/tokei_hakusho_shuppan/tokeichosa/kokugo_yoronchosa/pdf/93398901_01.pdf |
| kotora-keigo | コトラ (KOTORA JOURNAL) | 面接成功のカギは「言葉遣い」！敬語の極意を解説 | 2023-07-31 | https://www.kotora.jp/c/105785-2/ |
| mynavi-shibo | マイナビ転職 | 面接での志望動機・志望理由の答え方【例文あり】 | 2026-08-27 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/57/ |
| rh-common | ロバート・ハーフ | 転職の面接対策｜自己紹介から逆質問まで、よく聞かれる質問と回答例 | undated page | https://www.roberthalf.com/jp/ja/insights/landing-job/common-questions |
| ma-teiban | マイナビ転職エージェント | 転職の面接で聞かれることとは？よくある定番の質問26選と回答のポイント | 2026-10-07 | https://mynavi-agent.jp/knowledge/interview/1517.html |
| ma-1min | マイナビ転職エージェント | 自己PRを１分でまとめるプレゼン方法・注意すべきポイントと例文 | 2024-04-15 | https://mynavi-agent.jp/knowledge/common/116.html |
| gendai-voice | 日刊ゲンダイDIGITAL | (2ページ目) 相手に届く声に必要な4つのポイント…目を見て話すと「最適な声量」になる | 2025-11-26 | https://www.nikkan-gendai.com/articles/view/life/380723/2 |
| hirata-nhk | お茶の水女子大学日本言語文化学研究会『言語文化と日本語教育』13, pp.3-22 | 平田悦朗先生退官記念講演録 (speaker: former NHK announcer, 32 years at NHK) | 1997-06-20 | https://teapot.lib.ocha.ac.jp/record/38971/files/02_003-022.pdf |
| tk-short | 東洋経済オンライン (松本和也, 元NHKアナウンサー; free part only, rest paywalled) | 短いことが最善の道！ いつ終わるんだ？と思わせない | 2019-02-01 | https://toyokeizai.net/articles/-/567541 |
| ra-talk | リクルートエージェント | 面接でうまく話せない原因は？話し方のコツや事前準備を解説 | 2023-12-22 | https://www.r-agent.com/guide/jobinterview/4697/ |
| ma-renshu | マイナビ転職エージェント | 面接に練習は必要？1人でもできるやり方や回数について解説します。 | 2026-12-07 (metadata) | https://mynavi-agent.jp/knowledge/interview/1535.html |
| type-bou | type就活 (新卒; キャリアデザインセンター) | なぜ面接で棒読みになってしまうのか？―自分の言葉で伝えるためのコツ | 2026-11-11 (metadata) | https://typeshukatsu.jp/s/article/step/interview-step/128865/ |
| mynavi-web | マイナビ転職 | WEB（オンライン・リモート）面接の準備、マナー、当日の流れを解説 | 2025-09-08 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/web/ |
| type-web | type 転職ノウハウ | Web面接（オンライン面接）の準備や方法、マナーを解説 | 2025-01-17 (metadata) | https://type.jp/tensyoku-knowhow/technique/interview/online/ |
| smarthr | SmartHR Mag.（採用側調査） | 応募者の生成AI活用を踏まえ、61%が選考基準を見直し｜採用×AIに関する調査レポート | 2026-11-26 | https://mag.smarthr.jp/hr-management/employment/chosa-report-saiyou-ai/ |
