# Standard questions and answer templates (interview-question-templates)

The catalog of the answer scripts (`references/procedure-interview-scripts.md`). It holds five tables.

| Table | Holds |
|---|---|
| Templates | The elements of an answer in the order spoken, and its length |
| Questions | The standard questions, each with its wordings, its intent and its template |
| Checks | What an answer can lack, each with the question put to the user for it |
| Self-checks | The points that the user confirms after reading a script aloud |
| Final checklist | The answers that the preparation for one interview rests on |

`scripts/interview_catalog.py` reads the five tables. `scripts/validate_script.py` and `scripts/interview_status.py` work from what it reads. The headings of the tables are fixed: `## Templates`, `## Questions`, `## Checks`, `## Self-checks` and `## Final checklist`. The columns of each table are fixed as well.

A template names the parts of an answer and, for the questions asked most, how the script builds each part: where its material is stored, how much the script says and what moves to the follow-up lines. The content of every part comes from the user: the memo, the user's documents and the stored records.

## Where the questions come from

The questions are the ones that guides to mid-career interviews print, read on 2026-12-13: the guides of recruiting services for applicants, and the question lists that the same industry writes for interviewers [saponet-50, saponet-6, dsj-55, dsj-75, bizreach-hr]. A wording in the tables is the wording of a source. The Sources table marks the publishers.

The guides name a small set of standard questions and advise preparing the answers to them.

- One guide names 自己紹介, 職務経歴, 転職理由, 志望動機 and 自己PR as the standard questions and advises preparing their answers before the interview [rds-teiban]. Another names 自己紹介, 転職理由, 志望動機, 自己PR and 逆質問 as the five that every interview asks [doda-teiban]. Others name 職務経験, 転職理由, 志望動機 and 自己PR as the basic questions of a first interview [ra-teiban]; 自己紹介, 職務経歴, 転職・退職理由, 志望動機 and キャリアプラン as the five that are often asked [pasona-50]; and 自己紹介, 転職理由, 志望動機, 職務経歴とスキル, キャリアプラン and 逆質問 as the six main ones [rh-common].
- A public employment office gives 志望動機, 職務経歴 and 退職理由 as the three asked most [hw-taisaku].
- A course for interviewers states that most applicants come with answers prepared for the standard questions [saponet-5].

The column `Core` marks 13 questions.

- Ten are the kinds of question that the guides explain one by one: 自己紹介, 職務経歴, 転職理由, 志望動機, 自己PR, 長所と短所, 成功体験, 失敗体験, キャリアプラン and 逆質問. Among the pages read, four publisher groups or more explain each of them.
- Three are questions on the terms: 希望年収, 入社可能時期 and 他社の選考状況. The lists of three publisher groups or more print each of them. Their answers are facts that the user decides before the interview.

`scripts/interview_status.py` lists the core questions that have no script yet. The other questions are prepared when the user names them or when a question table of a posting holds them.

Limits of the reading:

- リクナビNEXT, リクルートエージェント and リクルートダイレクトスカウト belong to one company and count as one publisher group. マイナビ転職, マイナビ転職エージェント and サポネット count as one group.
- The pages for applicants of Indeed and of ビズリーチ could not be fetched. Nothing here rests on them.
- doda's pages for applicants refuse WebFetch and curl. The pages behind the keys that start with `doda-` were read on 2026-12-15 in a browser.
- The pages of リクナビNEXT behind [rn-teiban], [rn-jiko], [rn-pr], [rn-shibo] and [rn-taishoku] were read again on 2026-12-14 for the Build lists.
- The keys that start with `doda-ws` are the worksheets of 面接力アップ講座, a course that doda runs. The user handed them over as Word files, and they were read on 2026-12-15. A sheet is a form with numbered steps and a check list. The lecture behind the sheets was not read. A rule here therefore states what the applicant writes on a sheet, without the reasons of the lecture.
- No page that was read states how often each question is asked across companies. `Core` is the reading above, and it is no measured frequency.

## Templates

A template is the shape of the answer to one kind of question: its elements in the order spoken, and the length the script aims at. `Required` marks the elements that the script procedure asks for when the memo holds nothing for them. `scripts/interview_catalog.py` reads the heading, the `Length:` line and the table of each template.

The lengths are those the guides state. One answer takes about one minute, which is about 300 characters [ma-teiban]. A guide for practice gives one minute for the self-introduction and 30 seconds to two minutes for the other questions [mynavi-renshu]. The guides do not agree on every question, and the notes under each template give the range. The user can state another length, and the record keeps it in `seconds`.

A template can have a `Limit:` line under its `Length:` line. It is the longest time a source allows for the spoken answer. `scripts/validate_script.py` and `scripts/interview_status.py` compare the time that the user measured with it (`references/interview-script-format.md`, Reading aloud).

Under its table, a template of a question asked often has a `Build` list. The script procedure follows it in Step 1 and in Step 6 (`references/procedure-interview-scripts.md`).

| Item of a Build list | States |
|---|---|
| Material | The stored files that hold content for each element. The user's own texts of Step 1 of the script procedure serve every element beside them. An element the item leaves out is the user's own. It takes its content from those texts. The procedure asks for it when they lack it |
| Fixed lines | Sentences the script writes as they stand, with no question to the user |
| Size | The number of sentences each element takes. One sentence of a script runs 30 to 45 characters, so the counts add up to the length (Inference from the rate and the sentence limit of `references/spoken-style.md`) |
| The other items | What an element takes in, what stays out of 台本 and where it goes, each with the guide that states it |

A template may have no Build list. Its elements then take content from the user's own texts and answers. Each required element takes one to three sentences.

### `self_intro` 自己紹介

Length: 60 seconds. The guides give 30 seconds to 1 minute [ma-teiban], 45 to 60 seconds [ra-jiko], 1 minute at most [type-jiko], about 1 minute and 3 minutes at most [rh-common], 1 to 2 minutes or about 300 characters [rn-jiko], and about 1 minute or about 300 characters [doda-jiko]. One guide advises a 1-minute and a 3-minute version [type-jiko].

Limit: 180 seconds. On the sheet, the applicant confirms that the self-introduction took 3 minutes or less when read aloud [doda-ws1]. One guide gives the same upper bound [rh-common].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `greeting` | 挨拶と氏名 | no | The greeting, the name and thanks for the interview [ra-teiban, rn-jiko]. A fixed line of the Build list, or a line of the user's own | |
| `career` | 経歴の要約 | yes | The current or last job and the part of the career that bears on the posted job, in two or three points [rn-jiko, rds-teiban] | これまでの経歴のうち、最初に伝えたいのはどの部分ですか。今の（直近の）職種と担当を含めて、2〜3 点で教えてください。 |
| `strength` | 担当した仕事と力を入れたこと | yes | One piece of work from that career: what the user took on in it and what the user put effort into. A result with its figure stays in the memo and is told under 追加で聞かれたら | その経歴の中で、最初に伝えたい仕事を一つ挙げてください。その仕事で担当した内容と、力を入れたことも教えてください。 |
| `motive` | 応募の理由 | no | One sentence on why the user applied. The guides differ on whether it belongs here [rn-jiko, type-jiko, pasona-50] | |
| `closing` | 締めの言葉 | no | The closing words that hand over to the next question [rn-jiko, rds-teiban]. A fixed line of the Build list, or a line of the user's own | |

Build:

- **Material.** `greeting`: the name in the 履歴書. `career`: three sources. One is the sentence of 職務要約 in the 職務経歴書 that names the occupation. Another is the `context` lines of kind `employer` in the career map. They give the years. The third is the row of the map whose period runs to the present. `strength`: the `role` and `action` statements of one row that `career` names. Or it takes the `role` and actions of a stored episode of those rows. The effort comes from a sentence on what the user put effort into or took care over. Where the texts hold no such sentence, the element tells the work and the user's part. The `result` of the same row or episode goes into the memo for the follow-up line. `motive`: a stored answer to 転職理由 or to 志望動機.
- **Fixed lines.** `greeting` is 「{氏名}と申します。本日は貴重なお時間をいただき、ありがとうございます。」 and `closing` is 「本日はどうぞよろしくお願いいたします。」. Both guides print these two lines in their answers [rn-jiko, doda-jiko]. With no name in the files, the first line opens with 「〇〇と申します。」. A line of the user's own in the memo takes the place of either.
- **Size.** Five to seven sentences, 240 to 300 characters: one for `greeting`, two for `career`, one or two for `strength`, one for `motive` and one for `closing`. The answers that the guide prints run from 239 to 290 characters [rn-jiko].
- **`career` is a choice of two things.** The first sentence gives the whole in one line: the occupation or the field, and the years. The second gives the current work and the user's part in it. One earlier job is named when the `strength` comes from it or, under a posting id, when it is the job nearest to the posting. Every other row of the map stays out of 台本. Both guides name a self-introduction that goes through the career in order of time as a failure [rn-jiko, doda-jiko]. A long career is cut down to the current job and the work that bears on the posting [doda-jiko].
- **台本 holds the outline.** It tells periods, departments, work and the user's part. A position is said as the work taken on. The form is 「担当したのは…のPMです」 or 「…を担当しました」. The form 「PMをしてきました」 is left out.
- **`strength` is one piece of work.** It takes one or two sentences. They give what the user took on and put effort into. The guides place one result or one skill in the self-introduction [rn-jiko, ra-jiko]. One of them shows the result with its figure [rn-jiko]. This template keeps that result for 追加で聞かれたら. Its question there is 「その仕事では、どのような成果がありましたか。」. How the work was done goes there as well. The guide counts telling the whole 自己PR as the second failure [rn-jiko]. This answer names the points the user wants to be asked about [rn-jiko, doda-keireki].
- **`motive` is one sentence.** It says what drew the user to the posting, or which skill the user wants to use there [doda-jiko]. The reason to leave and the full 志望動機 are told when their own questions come. Telling them here is a failure the guide names [doda-jiko].
- **The material is the working career.** A trait of character and an event of student days are left for other questions [doda-jiko].
- **The employer.** `career` names the employer as the 履歴書 or the 職務経歴書 writes it, with the years and the user's work there [doda-jiko]. Where the files hold no name, the script says 現職 or 前職.
- **The order is past, present and future.** On the sheet, the self-introduction has these parts in this order [doda-ws1]. The future part is the shortest, and it closes the self-introduction [doda-ws1]. `career` and `strength` give the past and the present. `motive` gives the future: what the user wants to work on from now. When no point holds it, the check `no_future` applies.

### `career_summary` 職務経歴

Length: 60 seconds. No fetched guide gives a length for this question, so the length is that of one answer [ma-teiban].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `overview` | 経歴の全体像 | yes | The years of experience, the field and the employers or jobs, in order of time [ra-teiban] | これまでの経歴を一言でまとめると、どうなりますか。経験年数と、職種や分野を含めて教えてください。 |
| `main_work` | 中心となる業務と役割 | yes | The work that bears on the posted job, with the user's own role and its scale [rn-teiban, ra-teiban, rds-teiban] | 応募先の仕事に最も関係する業務はどれですか。そこでのご自身の役割と、規模（人数、件数、金額など）を教えてください。 |
| `result` | 工夫と成果 | no | What the user devised and what it produced, with figures [rn-teiban, type-answer, rh-common]. Told under 追加で聞かれたら | |
| `gained` | 身についた力 | no | The skill or knowledge the work left [pasona-50] | |
| `reuse` | 応募先での活かし方 | no | How the experience serves the posted job [rds-teiban] | |

Build:

- **Material.** The rows of the career map in order of time, each with its `role`, `situation`, `action` and `result` statements, and the lines under `context` with the kind `employer` for the years. The stored episodes of the row that `main_work` takes.
- **Size.** Five to eight sentences. `overview` takes three or four and `main_work` two. `gained` and `reuse` take one each where they hold a point.
- **台本 holds the outline.** The rule of the same name under `self_intro` applies. It covers the periods, the departments, the work and the wording of a position.
- **`overview` outlines the career in order of time.** Employer names follow the user's documents. Each job or period gets one clause or one short sentence. It says what it was and how long. It gives the user's part. A figure of its scale or an example of the work goes in where the files hold one. The step from one job to the next is said when the memo or a record states it. The guide calls this answer the career's outline and table of contents [doda-keireki].
- **`main_work` gives weight to one job.** It is the current job. Under a posting id it is the job nearest to the posting. The answer gives its scale and the user's role. The guide tells the applicant to stress what bears on the posting. It warns against a bare list of jobs [doda-keireki].
- **The detail goes under 追加で聞かれたら.** Each job that the files describe gets one `### ` line. The line is 「{仕事の名前}では、何を担当していましたか。」. Its role and result are the answer. The points of `result` go under the line of the job they belong to. The detail follows in the exchange with the interviewer [doda-keireki].

### `leaving_reason` 転職理由

Length: 60 seconds. No fetched guide gives a length. One guide gives the share: two parts for the reason to leave and eight parts for what the user wants from the change [ra-taishoku].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 転職の理由 | yes | The main reason in one sentence [ma-tenshoku] | 転職を考えた一番の理由を、一文で言うとどうなりますか。 |
| `background` | きっかけになった事実 | yes | The circumstance behind the reason as a fact, with a figure where the reason is about an amount [rn-taishoku, jac-taishoku] | その理由のきっかけになった事実を教えてください。時間、件数、期間など数字で言える部分があれば、数字も添えてください。 |
| `attempt` | 自分で試したこと | yes | What the user did about the circumstance in the current job [rn-teiban, jac-30, mf-mid]. Also how the user confirmed that the aim cannot be realised there [doda-ws3] | その状況に対して、今の（前の）職場でご自身が試したことや、変えようとしたことはありますか。今の職場では実現できないと確かめた経緯があれば、あわせて教えてください。 |
| `next` | 次の職場で実現したいこと | yes | What the user wants to do or become through the change [rn-teiban, ra-taishoku, ma-teiban] | 転職によって実現したいことは何ですか。次の職場でどんな仕事や働き方をしたいかを教えてください。 |

Build:

- **Material.** A stored answer of the user to this question or to S007, S010 or S080. The 履歴書 and the 職務経歴書 hold no reason to leave. A required element that neither a stored answer nor the user's own texts fill is asked.
- **Size.** Five to seven sentences: one for `conclusion`, one or two for `background`, one or two for `attempt` and one or two for `next`.
- **One reason, told as fact, attempt and aim.** `background` gives the circumstance with its figure. `attempt` says what the user tried and that it was not solved there. `next` says what the user wants from the change, and the answer ends on it [rn-taishoku, doda-tenshoku].
- **The share.** The guides differ. One gives two parts to the reason and eight to the aim [ra-taishoku]. Another prints answers that give most sentences to the circumstance and the attempt. It warns that the 志望動機 grows inside this answer [doda-tenshoku]. The sizes above follow the second.
- **Several reasons in a row are a failure the guide names** [doda-tenshoku]. The script tells the reason of `conclusion`. A second reason of the memo goes under 追加で聞かれたら, 「ほかに転職を考えた理由はありますか。」.
- **The reason and the plan agree.** The reason is what kept the user from the aim of the キャリアプラン. The 志望動機 follows from it [doda-tenshoku]. The check `differs` compares the three answers. The user says whether they connect in the section The story of three answers of the script procedure.
- **Aim, reason and obstacle.** On the sheet, the applicant writes the aim and then the reason for the aim [doda-ws3]. The last part is the reason the aim cannot be realised in the current job [doda-ws3]. The check list of the sheet adds that the applicant confirmed this as a fact [doda-ws3]. `next` holds the aim, and `background` holds the reason it cannot be realised. `attempt` holds what the user tried and how the user confirmed it. When no point says why the user came to want the aim, the check `aim_reason` applies.

### `motivation` 志望動機

Length: 60 seconds. The guides give about 1 minute and 3 minutes at most, about 300 characters [rn-shibo], 1 to 2 minutes [en-shibo], and 1 to 3 minutes [mynavi-shibo].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 入社したい理由 | yes | The reason in one sentence [rn-shibo, en-shibo] | この会社に入社したい理由を、一文で言うとどうなりますか。 |
| `basis` | 理由のもとになる経験 | yes | The experience, the skill or the event behind the reason [rn-shibo] | そう考えるようになった経験やきっかけを教えてください。 |
| `why_company` | この会社である理由 | yes | What this company has that the user's aim meets, in the company's own terms [rn-shibo, ra-teiban, rds-shibo] | 同じ業界のほかの会社と比べたとき、この会社を選ぶ決め手は何ですか。求人票や企業研究で印象に残った点があれば、それも挙げてください。 |
| `contribution` | 入社後に貢献できること | yes | How the user's experience serves the posted job [rn-shibo, rn-teiban, ma-teiban] | 入社後、ご自身の経験をどの仕事で活かしたいですか。 |
| `closing` | 入社への意欲 | no | One closing sentence on the wish to join [rn-shibo] | |

Build:

- **Material.** `basis`: a stored answer to 転職理由 and the row of the career map behind it. `why_company`: the sentences of the posting check and of the research report, shown to the user as quotations. `conclusion`, `contribution` and the user's reason for choosing the company are the user's own.
- **Size.** Six to eight sentences: one for `conclusion`, one or two for `basis`, two for `why_company`, one or two for `contribution` and one for `closing`.
- **`why_company` names one thing of this company in the company's own terms** and says where it meets the user's aim. The guide names three failures: eagerness with nothing concrete, pay and benefits alone, and content that fits any company [rn-shibo]. An answer that repeats the company's own page and stops there is a fourth [rn-teiban]. The reason is the point where the user's own aim in work meets a strength or a feature that this company alone has [doda-shibo].
- **The aim is the one of the 転職理由.** `conclusion` here and `next` of the 転職理由 state the same aim [rn-shibo]. The check `differs` compares the two.
- **`closing` says the wish to join in words.** It also gives what the user wants to take on after joining [doda-shibo].
- **What the user saw of the company.** On the sheet, the applicant tries the company's product or service and writes what was felt [doda-ws4]. Where it cannot be tried, the applicant looks up the company's customers and the cases of its use [doda-ws4]. What the user used, saw or looked up is a point of `why_company` in the user's own words. When no point holds it, the check `no_experience` applies.

### `self_pr` 自己PRと強み

Length: 60 seconds. No fetched guide gives a length for this question.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 強み | yes | One strength, stated first [ra-tsuyomi, rds-teiban, rn-teiban] | 一番伝えたい強みを一つ、一言で言うと何ですか。 |
| `episode` | 根拠になる出来事 | yes | One event of the user's work that shows the strength: the circumstance, what the user did and how [ra-tsuyomi, rn-pr, hw-point] | その強みを発揮した仕事上の出来事を一つ教えてください。どんな状況で、ご自身が何をしたかを含めてください。 |
| `result` | 成果 | yes | What the action produced, with figures [rds-teiban, hw-point] | その出来事の結果はどうなりましたか。数字で言える成果があれば、数字も添えてください。 |
| `reuse` | 応募先での活かし方 | yes | How the strength serves the posted job [ra-tsuyomi, ma-teiban, type-answer] | その強みを、次の仕事でどう活かしたいですか。 |

Build:

- **Material.** `conclusion`: a sentence of the 自己PR in the user's documents that names a strength, or a stored answer of the user. `episode` and `result`: one stored episode, or one row of the career map that holds a `result` statement. `reuse` is the user's own.
- **Size.** Six to eight sentences: one for `conclusion`, three or four for `episode`, one for `result` and one for `reuse`. `episode` opens with one sentence on the job it comes from. It then goes in the order circumstance, task and action [rn-pr, doda-pr].
- **One strength in one script.** The guides give one strength [rn-teiban] or one to two [doda-pr]. When the documents name two strengths or more, the script takes the one with a stored episode behind it, or under a posting id the one nearest to the requirements of the posting. Each other strength gets a line under 追加で聞かれたら, 「ほかに強みはありますか。」.
- **The 自己PR of a document is material.** Its sentences are written for the eye and list several results. The script takes one event out of it and tells that event with its result. A self-introduction is brief, and a 自己PR carries the event and the result [rn-pr]. A strength that is a trait of character alone, and a strength with no event behind it, are the two failures the guide prints [doda-pr]. The check `abstract` asks for the event.
- **Skills of two kinds in one event.** The sheet sorts skills into テクニカルスキル（専門知識、技術）, ポータブルスキル（他の仕事でも活かせるスキル） and ヒューマンスキル（忍耐力、調整力、コミュニケーション能力など） [doda-ws2]. On its check list, the applicant confirms two of these kinds or more in a 自己PR [doda-ws2]. The script still tells one strength with one event. How the user did the work shows a second kind. When the points hold one kind alone, the check `one_skill_kind` applies.
- **Under a posting id, the strength meets a requirement.** On the sheet, the applicant compares their experience and skills with the work of the company [doda-ws2]. The skills that serve there go into the 自己PR [doda-ws2]. The check `off_requirement` quotes a requirement of the posting, and its answer is the experience that meets it.

### `weakness` 短所

Length: 60 seconds. One guide gives 1 to 2 minutes and one weakness [rn-tansho].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 短所 | yes | One weakness, stated first [rn-tansho, type-chotan] | 短所として話すことを一つ、一言で言うと何ですか。 |
| `scene` | 短所が出た場面 | no | One scene of the user's work in which the weakness showed, described by the user's own text as their own weakness | |
| `action` | 補うためにしていること | yes | What the user does now to make up for it [rn-tansho, ra-teiban, jac-30, type-answer] | その短所を補うために、今、実際にしていることは何ですか。 |
| `closing` | 入社後の姿勢 | no | One sentence on how the user keeps working on it [rn-tansho] | |

Build:

- **Material.** `scene`: a scene that the user's own text describes as their own weakness. With no such scene, the element stays empty and the script leaves it out. `conclusion` and `action` are the user's own. `conclusion` comes from the user's texts only where a sentence calls it the user's weakness. Without such a sentence its question asks for it. The same holds for `weakness` of the template `strength_weakness`.
- **Size.** One to three sentences for each element that holds a point.

### `strength_weakness` 長所と短所

Length: 120 seconds. One guide gives about 2 minutes for the whole answer [mynavi-chotan].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `strength` | 長所 | yes | One strength, stated first [type-chotan] | 長所として話すことを一つ、一言で言うと何ですか。 |
| `strength_episode` | 長所の根拠 | yes | One event of the user's work that shows the strength [hw-point] | その長所が表れた仕事上の出来事を一つ教えてください。 |
| `weakness` | 短所 | yes | One weakness. The guides advise one that is tied to the strength [ma-teiban, type-chotan] | 短所として話すことを一つ、一言で言うと何ですか。 |
| `weakness_action` | 短所を補うためにしていること | yes | What the user does now to make up for it [rn-tansho, type-answer] | その短所を補うために、今、実際にしていることは何ですか。 |

### `episode` 経験のエピソード（STAR）

Length: 90 seconds. No fetched guide gives a length for these questions. The length is that of the notes of the preparation for one posting (`references/procedure-episodes.md`, Part 3).

The four parts of STAR keep the definitions of the episode procedures: SITUATION（状況）は自身が置かれた状況や仕事内容、TASK（タスク）は達成しなければならなかった目標、ACTION（アクション）は自身がとった行動、RESULT（結果）は行動の結果である。The material of this template is a stored episode record, and its elements take the fields of the record.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 何の話か | yes | The episode in one sentence, stated first [rn-seikou, ma-seikou] | これから話す出来事を一文で言うと、どうなりますか。 |
| `situation` | SITUATION（状況） | yes | `period`, `situation` and `role` of the record | そのときの状況と、ご自身の立場を教えてください。 |
| `task` | TASK（タスク） | yes | `task` of the record | そのとき達成しなければならなかった目標は何でしたか。 |
| `action` | ACTION（アクション） | yes | The `did` of each action, with the `reason` of the decisive one | 目標に向けて、ご自身が実際に取った行動を、起きた順に教えてください。 |
| `result` | RESULT（結果） | yes | `result` of the record, with its figures | その行動の結果、状況はどう変わりましたか。数字で言える成果があれば、数字も添えてください。 |
| `learning` | 学び | no | `lesson` of the record [ma-seikou] | |
| `reuse` | 応募先での活かし方 | no | How the experience serves the posted job [ma-seikou, rn-seikou] | |

Build:

- **Material.** One stored episode record, chosen by the section Answers on an experience of the script procedure.
- **Size.** Nine to twelve sentences: one for `conclusion`, one or two for `situation`, one for `task`, three or four for `action`, one or two for `result` and one for `learning`.
- **`action` is the larger part.** It gives the actions in the order taken, with the reason of the decisive one. The guides ask for the problem, what the person devised and the process, with figures [rn-teiban, doda-keireki]. The process shows whether the person can repeat the result [doda-keireki]. The other reasons, the difficulties and the alternatives go under 追加で聞かれたら.
- **One piece of work.** A record that `scripts/episode_status.py` marks 仕事全体をまとめた記録 holds several pieces of work. The answer tells one of them, and the user names it.

### `failure` 失敗体験

Length: 90 seconds. No fetched guide gives a length. One guide advises a failure that can be told correctly in a short time [rn-shippai].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | どんな失敗か | yes | The failure as a fact, stated first [rn-shippai, ra-shippai] | どんな失敗だったかを、一文で言うとどうなりますか。 |
| `cause` | 背景と自分の原因 | yes | The circumstance and the part of the cause that lay in the user's own conduct [rn-shippai, mynavi-shippai, ra-teiban] | その失敗はどんな状況で起きましたか。ご自身の行動で原因になった部分も教えてください。 |
| `action` | 対処 | yes | What the user did after the failure [rn-shippai, ra-shippai] | 失敗のあと、ご自身はどう対処しましたか。 |
| `learning` | 学んだこと | yes | What the user learned [rn-shippai, pasona-50, jac-shippai] | その失敗から学んだことは何ですか。 |
| `now` | 今の行動 | yes | What the user does now so that it does not happen again [ra-teiban, jac-shippai] | 同じ失敗を繰り返さないために、今、実際にしていることは何ですか。 |

Build:

- **Material.** A stored episode with the theme `failure`. Or an event the user's own text marks with regret. An event marked with a fault of their own counts too. In a record, `situation` gives the circumstance of `cause`. The actions give `action`, and `lesson` gives `learning` and `now`. With no such event, the elements are asked.
- **The user's own part in the cause is a sentence of the user.** It comes from their text. `cause` states it when the user's text calls it their own. Some things are circumstances. These are an `obstacle` of an action and a shortfall of the result. A cause that lay with the organisation is one too. `cause` may hold the circumstance alone. The check `others_fault` then asks for the user's part with one question.
- **Size.** Nine to twelve sentences: one for `conclusion`, two or three for `cause`, two or three for `action`, one or two for `learning` and one or two for `now`.
- **The answer runs to `now`.** It states the user's own part in the cause, then the analysis, then what the user does differently [rn-teiban, doda-keireki]. One piece of work, as in the template `episode`.

### `career_plan` キャリアプラン

Length: 90 seconds. One guide gives 2 to 3 minutes [rn-vision]. The others give no length.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `vision` | なりたい姿 | yes | What the user wants to be doing, with the point in time: the kind of work, the speciality or the position [rn-teiban, ra-teiban, ma-teiban] | 3 年後や 5 年後に、どんな仕事や役割を担っていたいですか。時期も添えて教えてください。 |
| `reason` | そう考える理由 | yes | The reason and the experience behind it [rn-vision] | そうなりたいと考える理由と、そのもとになった経験を教えてください。 |
| `steps` | そのためにすること | yes | The experience to gain and the steps toward it [rn-teiban, ra-teiban, rn-vision] | そこに近づくために、入社後まず何に取り組みたいですか。 |
| `fit` | 応募先との接点 | no | Where the plan meets the posted job and the company [ra-plan, jac-30] | |

Build:

- **Material.** A stored answer of the user to this question or to S081, S082 or S083. Also `next` of a stored answer to 転職理由. A plan is absent from the 履歴書 and the 職務経歴書. A required element that neither a stored answer nor the user's own texts fill is asked.
- **Size.** `vision` takes three or four sentences, `reason` two, `steps` two and `fit` one. The script then has eight to ten sentences.
- **Horizons, and the middle one in detail.** On the sheet, the applicant writes the daily work after joining [doda-ws5]. The state three to five years after joining comes next [doda-ws5]. The state five to ten years after joining comes last [doda-ws5]. The applicant then writes the purpose and the means of the middle one [doda-ws5]. `vision` gives them in the order of time. The daily work and the far horizon take one sentence each, and the middle horizon takes two. `reason` is the purpose of the middle horizon, and `steps` is its means. When the points lack a horizon, the check `one_horizon` applies.
- **The plan and the reason to leave agree.** The check `differs` compares this answer with the 転職理由 and the 志望動機. The user says whether the answers connect in the section The story of three answers of the script procedure [doda-ws6].

### `after_joining` 入社後にやりたいこと

Length: 60 seconds. No fetched guide gives a length for this question.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | やりたい仕事 | yes | The work the user wants to take on, in the terms of the posting | 入社後、まず担当したい仕事は何ですか。 |
| `basis` | 活かせる経験 | yes | The experience of the user that the work draws on [ra-teiban] | その仕事に活かせるご自身の経験は何ですか。 |
| `contribution` | 生み出したい成果 | no | What the user wants to produce in it | |

### `reverse_questions` 逆質問

Length: 60 seconds. The guides advise two or three questions in the interview [ra-gyaku27, type-gyaku, hw-point] and more in reserve: three or four [rn-gyaku], or five to ten [type-gyaku].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `question_1` | 1 つ目の質問 | yes | The question the user most wants answered, with the user's own premise before it [rds-teiban, jac-gyaku] | 面接で一番確かめたいことは何ですか。そう思った理由や、ご自身で調べて分かったこともあれば添えてください。 |
| `question_2` | 2 つ目の質問 | yes | A question from another angle: the company and its business, the work, or the culture [rn-gyaku] | 別の角度から確かめたいことはありますか。仕事の内容、入社後の役割、組織や社風などです。 |
| `question_3` | 3 つ目の質問 | no | A third question | |
| `reserve` | 予備の質問 | no | Questions held in reserve for the case that the interview has already answered the others [type-gyaku] | |
| `closing` | 締めの言葉 | no | The thanks that close the questions [jac-gyaku] | |

Build:

- **Material.** The material that item 4 of the section Answers for one posting gathers in the script procedure. It is shown to the user as quotations. Each question is the user's own. The user picks from the material or writes another.
- **Size.** 台本 speaks `question_1` to `question_3`, one or two sentences each, and `closing`. `reserve` holds every other question, one point each.
- **At least five questions.** On the sheet, the applicant prepares five or more [doda-ws7]. The guides advise two or three in the interview and more in reserve [ra-gyaku27, rn-gyaku, type-gyaku]. The check `few_questions` counts the points of `question_1`, `question_2`, `question_3` and `reserve`.
- **In the wording to ask.** A point is the question as the user will say it [doda-ws7]. A topic alone, such as 配属先の体制, is asked back with the question of the element.
- **Questions on the terms.** The sheet sorts the questions into 会社の理念・ビジョン, 会社の事業, 人・仕事内容, 条件・福利厚生 and その他 [doda-ws7]. The applicant takes out those on the terms where possible. One that has to be asked is worded positively [doda-ws7]. The check `terms_question` applies to each such question. `terms_only` applies when every question is one.

### `salary` 希望年収

Length: 30 seconds. No fetched guide gives a length. The length follows the guide that gives 30 seconds to 1 minute for one answer [ma-renshu].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `amount` | 希望額 | yes | The amount or the range the user wishes for [jac-nenshu] | 希望する年収の金額、または幅を教えてください。 |
| `basis` | 根拠 | yes | The basis of the amount in the user's work: experience, skills, results, or the range of the posting [ra-nenshu, jac-nenshu] | その金額の根拠として話せることは何ですか。経験、スキル、実績、求人票の年収の幅などです。 |
| `room` | 相談の余地 | no | The lowest amount, or the terms under which the user would talk about another one | |

### `start_date` 入社可能時期

Length: 20 seconds. No fetched guide gives a length.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `date` | 入社できる時期 | yes | The date or the month from which the user can start [ma-itsukara, jac-itsukara] | 入社できる時期を、月または日付で教えてください。 |
| `reason` | その時期になる理由 | yes | The handover, the notice period of the employer or another reason for the date [ma-itsukara] | その時期になる理由を教えてください。引き継ぎにかかる期間や、退職の申し出から退職までの期間などです。 |

### `other_applications` 他社の選考状況

Length: 30 seconds. No fetched guide gives a length.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `status` | 応募の状況 | yes | The number of companies and the stage of each, as they are. The names of the companies are not needed [mynavi-tasha, ra-tasha] | ほかに応募している会社の数と、それぞれの選考の段階を教えてください。社名は不要です。 |
| `axis` | 応募先に共通すること | yes | What the companies applied to have in common [mynavi-tasha] | 応募している会社に共通する点は何ですか。業界、職種、仕事の内容などです。 |
| `position` | この会社の位置づけ | no | How the user places this company among them, as the user sees it now | |

### `terms` 勤務条件の可否

Length: 20 seconds. No fetched guide gives a length.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `answer` | 可否 | yes | Whether the user accepts the term: a transfer, overtime, work on days off or a place of work | その条件は受けられますか。受けられる、条件付きで受けられる、受けられない、のどれかで教えてください。 |
| `condition` | 条件や事情 | no | The condition under which the user accepts it, or the circumstance behind the answer | |

### `career_concern` 経歴について確かめる質問

Length: 45 seconds. No fetched guide gives a length.

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `fact` | 事実 | yes | The fact the question asks about: the period without work, the number of job changes, the short tenure or the change of occupation | 質問されている点について、事実を教えてください。期間や回数を含めてください。 |
| `reason` | 理由 | yes | The reason and the circumstance, as they were | そうなった理由を教えてください。 |
| `gained` | その間に得たこと | no | What the user did or learned in that time | |
| `now` | これから | yes | What the user does differently now, or wants from the next job | 今後についてはどう考えていますか。次の職場で長く続けるために決めていることがあれば教えてください。 |

### `point` 一つの考えを答える質問

Length: 60 seconds. The order is the one the guides give for every answer: the conclusion first, and the reason and the concrete content after it [rn-teiban, hw-point].

| Key | Element | Required | Holds | Question when the memo lacks it |
|---|---|---|---|---|
| `conclusion` | 結論 | yes | The answer to the question in one sentence | この質問にひと言で答えると、どうなりますか。 |
| `reason` | 理由 | yes | Why the user thinks so | そう考える理由は何ですか。 |
| `example` | 具体的な出来事 | yes | One event of the user's work or life that shows it | そう考えるようになった出来事や、それが表れた場面を一つ教えてください。 |
| `closing` | まとめ | no | One sentence that returns to the conclusion or links it to the posted job | |

## Questions

One row is one question. `Question` is the wording used as the heading of the script. `Other wordings` holds wordings and neighbouring questions that the sources print for the same topic, separated by `／`. `Intent the source states` quotes one sentence of a source, in 「」 with its key. `The sources state none` marks a question that the sources print without an intent. `Scope` is `common` when one answer serves every posting, and `posting` when the answer names the company or the posted job. A user can keep an answer to a `common` question for one posting as well (`references/interview-script-format.md`, Scope).

An interviewer words a question in more than one way. The script procedure matches the question the user names against `Question` and `Other wordings`, and a question that matches no row becomes a question of the user's own (`X` id) with the template `point` or the one the user picks.

The intent is the source's account of why the question is asked. It is shown to the user beside the missing elements, and it is no criterion of a company. The criteria of one posting come from the preparation for one posting (`references/procedure-episodes.md`, Part 2).

### 自己紹介と経歴

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S001 | 自己紹介をお願いします | 簡単に自己紹介してください／経歴や実績を交えて簡単に自己紹介をお願いします／1～2分程度で自己紹介お願いします | 「採用担当者は、求職者の第一印象やコミュニケーション能力、これまでの経験が自社でどのように生かせるかを自己紹介からすでに見ています。」[jac-30] | `self_intro` | common | yes |
| S002 | これまでの職歴を教えてください。 | 現在（これまで）の仕事内容を教えてください／簡単にこれまでのご経歴を教えていただけますか？／現職（前職）の業務内容を教えてください | 「これまで身に付けたスキルが自社で発揮され、活躍に繋がるかどうかを判断します。」[rds-teiban] | `career_summary` | common | yes |
| S003 | 担当していたプロジェクトの規模やポジションを教えてください | 現職では、どのような責務を負っていますか？ | The sources state none | `career_summary` | common | no |
| S004 | 使用経験のある言語、ツールは何ですか？ | 〇〇についての知識や経験はありますか？／〇〇のような仕事をお任せした場合、業務に対応できますか？／どんな商品を扱ってきましたか？ | 「今までの経験が転職後も活かせるか否かを探る質問です。」[ra-23] | `point` | common | no |
| S005 | 部下へのマネジメントの経験はありますか？ | マネジメントの経験はありますか？／チームのマネジメントやリーダーを経験したことはありますか？／リーダーとして業務に当たったご経験はありますか？ | 「マネージメントスキルの適性は、どのような職種の採用であっても把握しておきたい内容です。」[saponet-50] | `point` | common | no |

### 転職理由

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S006 | 転職理由を教えてください | なぜ転職しようと思ったのですか／前職を辞めた理由を教えてください／転職活動を始めるに至った経緯を教えてください／今回の転職で叶えたいことはありますか？ | 「採用担当者が転職理由・退職理由を聞く最大の目的は、「同じ理由で早期退職する可能性がないか」を確認することです。」[rn-taishoku] | `leaving_reason` | common | yes |
| S007 | 現職/前職で感じていた不満はありますか？ | 前職で最も負担に感じたことは何ですか？／前職の気に入っている点、改善が必要な点はどのようなところですか？／今までの仕事にどんな不満を持っていましたか？ | 「この質問は、応募者が何を不満に感じて退職に至ってしまうのかを知るために行われています。」[jac-30] | `leaving_reason` | common | no |
| S008 | よい結果を出しているのに、なぜ現職を辞めるのですか？ |  | 「現職への不満を探る鋭い質問です。」[ma-surudoi] | `leaving_reason` | common | no |
| S009 | この条件なら、現職に残ろうかなと思うものは何ですか？ |  | 「応募者が仕事に求める条件を把握し、マッチング度を図る目的があります。」[ma-surudoi] | `point` | common | no |
| S010 | 転職するにあたり、一番求めている条件はなんですか？ | 転職先を選ぶ際は何を重視されますか？／どのような視点で志望企業を選んでいますか？／志望企業を選ぶ基準は何ですか？ | 「この質問は、入社したら長く働いてくれるか、応募者がその企業に合っているのかを確認するために行われます。」[jac-30] | `point` | common | no |
| S011 | この会社には入社したくないと思う条件を教えてください |  | 「重視しているポイントを知ることで、ミスマッチを防ぎたいという意図があります。」[ma-surudoi] | `point` | common | no |
| S012 | 現職（前職）を選んだ理由を教えてください |  | 「採用担当者は、あなたが計画性を持ってキャリアを構築しているかを確認したいと考えているためです。」[ma-teiban] | `point` | common | no |
| S013 | 新卒時の就職活動では、希望どおりの会社に入社しましたか？ |  | 「社会人経験が3年未満の第二新卒応募者に対して多い質問ですが、自社でも短期間で転職をするといった同様の問題が起きないか懸念を抱き、仕事の捉え方を確認するためにこの質問をします。」[mynavi-qa02] | `point` | common | no |
| S014 | 転職が多いのはなぜですか？ | 転職回数が多いようですが、どんな事情があるのでしょう？／転職回数が多いようですが、それはなぜですか？／同年代の方と比べて転職回数が多いようですが、その理由を教えてください | 「この質問の目的として、採用担当者は「この会社でもすぐに辞めてしまうのでは？」との考えから、転職回数が多い求職者に対しては問いかけます。」[jac-30] | `career_concern` | common | no |
| S015 | 現職の在籍期間が短いのですが、なぜ転職を考えているのか教えてください |  | 「面接官は、定着率の低さを心配しています。」[ma-surudoi] | `career_concern` | common | no |
| S016 | ブランクがある理由を教えてください | A社からB社に転職したとき、ブランクがあったようですが。／職歴にブランクがありますが、何をしていましたか？また理由を教えてください／職歴に〇ヶ月ほどのブランクがありますが、この間はどのように過ごされていましたか？ | 「職務経歴書にブランクがある場合、採用担当者は「病気やけがが理由で仕事が行えなかった」「転職活動を行っていたが採用されなかった」など、明確なブランク理由を確認しようとします。」[jac-30] | `career_concern` | common | no |
| S017 | なぜ、アルバイト（派遣）雇用だったのですか？ |  | 「この質問は、正社員として帰属意識を持って業務を全うできる人材かどうかを見極める意図があります。」[mynavi-qa06] | `career_concern` | common | no |
| S018 | 前回、転職した際はどのような理由でしたか？ |  | 「この質問は、どのような理由で転職しているのかを確認するために行われる質問です。」[jac-30] | `career_concern` | common | no |

### 志望動機と応募先の理解

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S019 | 当社を志望した理由をお聞かせください | 志望動機を教えてください／なぜ当社に応募したのですか？／今回の募集のどこに興味を持ちましたか？ | 「志望動機は、応募者の適性と熱意を確認するための質問です。」[rn-teiban] | `motivation` | posting | yes |
| S020 | 他社でなく当社を志望するのはなぜですか？ | 当社の強みだと思われる点を3つ挙げていただけますか？／同業他社ではなくどうして当社なのですか？／同業他社が多い中で当社を選んだのはなぜですか？ | 「この質問では、しっかりと業界研究を行っているか、いろいろな会社を見ている中で、この会社への入社する意欲が高いかどうかを確認することができます。」[jac-30] | `motivation` | posting | no |
| S021 | 弊社は大企業ではない（有名でない）のですが、なぜ志望されたのですか？ | 当社の知名度は決して高くないと思いますが、なぜ当社を志望したのですか？ | 「採用担当者は、他社ではなくどうして自社なのかという具体的な志望動機を確認したいために、この質問をします。」[mynavi-qa05] | `motivation` | posting | no |
| S022 | なぜこの業界に転職しようと思いましたか？ | なぜ新しい業界、業種へ転職しようと思ったのですか？／なぜ新しい業界へ転職しようと思ったのですか？／あなたの話を聞いていると、別の業界の方が良いように思うのですが、なぜこの業界なのですか？ | 「転職で重視されるのは実務経験のため、異業種から転職しても「十分にこれまでの経験を生かせるか」「業界への理解度は十分か」という部分を確認するためです。」[jac-30] | `point` | common | no |
| S023 | 希望する職種を選んだ理由はなんですか？ | なぜ営業職を選んだのですか？／経理職を志望する理由を教えてください。 | 「この質問の意図としては、求職者の当該職種への理解や意欲を確認することにあります。」[jac-30] | `point` | common | no |
| S024 | なぜ、経験のある○○職を続けようと思わなかったのですか？ |  | 「この質問には、キャリアチェンジの理由から、あなたの仕事への意欲と今後のキャリアビジョンを見極める意図があります。」[mynavi-qa04] | `point` | common | no |
| S025 | 当社にどんな印象をもっていますか？ | 弊社はどのような企業だとお考えですか？印象を教えてください。／当社に対して抱いている印象をお聞かせください／当社にはどのような印象をお持ちですか？ | 「あなたの思い描く企業像と実状とに齟齬が生じていないか、あなたがどの程度、企業研究をしているかを探るための質問です。」[ra-23] | `point` | posting | no |
| S026 | 当社の企業ビジョンについて、あなたの意見を聞かせてください | 当社の企業理念をどのように感じられましたか？／当社の企業ビジョンに共感できますか？ | 「この質問から、あなたが自社についてどれだけ概要を把握しているか確認し、自社への入社意欲を見極めるのです。」[mynavi-qa05] | `point` | posting | no |
| S027 | 当社の商品・サービスはどこを改善したらいいと思いますか？ |  | 「この質問は、その企業への志望度がどれくらい高いのかを判断するのが目的です。」[jac-30] | `point` | posting | no |
| S028 | 当社に課題があれば教えてください | 当社がもっと成長すべき部分はどこだと思いますか？ | 「面接官は、この質問から企業研究を行っているか、入社意欲が高いか、問題認識力や改善力があるかなどを見極めています。」[mynavi-niji] | `point` | posting | no |
| S029 | 現職/前職と当社の違いをどのようにお考えですか？ |  | 「この質問は、応募者がその企業のことを調べた上で、入社後のイメージができているかどうかを知るために行われます。」[jac-30] | `point` | posting | no |
| S030 | 業界の現状について意見を聞かせてください。 | 10年後のこの業界はどのようになっていると思いますか？／10年後に、この業界はどのようになっていると思いますか？ | 「相手は、あなたがどれだけ業界・企業研究をしているか、興味を抱きモチベーション高く仕事に取り組めるかを知りたいと考えています。」[ra-23] | `point` | common | no |
| S031 | どのようなかたちで当社を知りましたか？ |  | 「この質問は、応募者の情報収集能力やその企業への志望度を確認するために行われます。」[jac-30] | `point` | posting | no |
| S032 | 当社で働く意義はどこにあると思いますか？ |  | 「また、応募者の価値観を確認している場合もあります。」[ma-surudoi] | `point` | posting | no |
| S033 | 当社が業界ナンバーワンを維持している秘訣は何があると考えられますか？ |  | 「「企業を理解しているか」「論理的思考能力があるか」を見る質問です。」[ma-surudoi] | `point` | posting | no |
| S034 | 当社に入社後、あなたの人生はどのようなものになりますか？ |  | 「魅力づけに加えて、「企業への理解度」「価値観」を見る質問です。」[ma-surudoi] | `point` | posting | no |
| S035 | この仕事には何が大切だと思いますか？ | 営業の仕事にどんなイメージを持っていますか？／この仕事をするうえで一番大事な資質は何だと考えていますか？ | 「こちらの質問も、想像と実務との間にギャップが生じていないかを確認する意図があります。」[ra-23] | `point` | common | no |

### 経験と強み

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S036 | 自己PRをお願いします | 自己PRをしてください／これまでの経験を踏まえ、自己PRをしてください／これまでのご経験に触れながら自己PRをお願いします。 | 「自己PRでは、応募者の強みが、自社の業務で活かせる経験・スキルかを見極めようとしています。」[rn-teiban] | `self_pr` | common | yes |
| S037 | あなたの強みを教えてください | あなたの強み、得意とすることを教えてください／あなたが業務で得たスキルや強みをお聞かせください／あなたの得意な分野について教えてください。 | 「採用ポジションの業務・役割の遂行に必要な能力を備えているかどうかを見ています。」[ra-teiban] | `self_pr` | common | no |
| S038 | 当社があなたを採用する最大のメリットは何だと思いますか？ | 弊社があなたを雇う決め手はどのような点にあるとお考えですか？／今回の求人募集に、あなたが適任である理由を教えてください。／当社があなたを採用するメリットはありますか？ | 「自社とのマッチング度を、答え方から見極めるための質問です。」[ma-surudoi] | `self_pr` | posting | no |
| S039 | これまでの経験をどのように活かせると考えていますか？ | 未経験の職種となりますが、これまでの経験を弊社でどのように活かせると考えていますか？／弊社で活かせると考える、ご自身の経験や強みを教えてください。／当社で活かせると思う経験やスキルは何ですか？ | 「即戦力となる人材を採用するには、面接の段階で、転職希望者のスキルや実務能力を正確に把握しなければなりません。」[dsj-55] | `self_pr` | posting | no |
| S040 | あなたの長所と短所を教えてください | あなたの長所（強み）・短所（弱み）をお聞かせください／ご自身では、長所（強み）・短所（弱み）はどこだと認識していますか？／長所と短所を教えてください | 「自分自身の特性を客観的に理解できているか」[rn-teiban] | `strength_weakness` | common | yes |
| S041 | あなたの短所を教えてください | あなたの弱点は何ですか？／短所をどのように克服しようとしていますか？／ご自身の中で、今後改善していきたいと考えていることはありますか？ | 「面接担当者は求職者が客観的な視点で自己分析できているかを知りたいのです。」[ra-tansho] | `weakness` | common | no |
| S042 | 仕事での成功体験を教えてください | 今までの仕事で最も誇れる実績や成功体験は何ですか？／職務経歴書に書かれている成果を挙げられた要因は何ですか？／これまでで一番成果を出した仕事は何ですか？ | 「一般的に、過去の成功体験を通じて、価値観や仕事への取り組み姿勢、成功の定義を確認しているケースが多いようです。」[rn-seikou] | `episode` | common | yes |
| S043 | 仕事での失敗体験を教えてください | これまで大きな失敗をした経験はありますか？／仕事で大きな失敗を経験したことはありますか？／大きなミスをしたことはありますか、どのように対処しましたか | 「失敗からどのような教訓を得たか」「困難な状況からどのように立ち直ったか」[rn-teiban] | `failure` | common | yes |
| S044 | これまでに経験した大きな挫折について教えてください。 | その挫折に対して、どのように乗り越えましたか？／これまでに大きな挫折をしたことがありますか？その際に、どのように解決しましたか？／過去の挫折経験から学んだことは何ですか？ | 「こうした点を確認することで、転職希望者のストレスの許容量や苦境を乗り越える精神的な柔軟性などのストレス耐性を見極められるでしょう。」[dsj-55] | `failure` | common | no |
| S045 | これまでで、最も厳しかった仕事は何ですか？ |  | 「あなたのストレス耐性と仕事の取り組み方を見極める意図でこの質問をします。」[mynavi-qa12] | `episode` | common | no |
| S046 | これまでの仕事で最も誇れる仕事は何ですか？ | 仕事で、最も「成長できた」と感じた経験は何ですか？／印象に残っている、特に力を発揮した、業務はどのようなことでしたか？／業務上、最も報われた（報われなかった）経験を教えてください。 | 「応募者の経験・スキルが自社にマッチしているか（経験やスキルのレベルの再確認）」[rn-teiban] | `episode` | common | no |
| S047 | 現職（前職）での成果について詳しく教えてください |  | 「これらの質問によって、自社の業務への適性や、問題解決能力の有無を判断できます。」[bizreach-hr] | `episode` | common | no |
| S048 | 現職（前職）で困難だった経験があれば教えてください | 困難な課題に直面した時、どのようにアプローチしますか？／困難を乗り越えた経験について教えてください | 「面接官は、この質問から困難なことを認識して状況分析を行い、どのように対応したかを見極めています。」[mynavi-ichiji] | `episode` | common | no |
| S049 | 営業成績を教えてください。 | 前職もしくは現職で与えられた目標について教えてください。／その目標を達成するために、どのような取り組みを行いましたか？／会社から与えられていた目標はどのようなものでしたか？ | 「営業能力をストレートに問うことで、職務経歴書と齟齬がないかを確認し、売上目標達成への意欲も見ています。」[ra-23] | `point` | common | no |
| S050 | 売上目標が未達になりそうなとき、あなたはどう対応しますか？ |  | The sources state none | `point` | common | no |
| S051 | 営業で気を付けていること、工夫していることはありますか？ | 担当していた業務で成果を出すためにどのような工夫をしていましたか？ | 「営業担当者としてミッション遂行にどのように努めてきたかを確認し、ポテンシャルを探る質問です。」[ra-23] | `point` | common | no |
| S052 | あなたが担当した業務における課題について教えてください | プロジェクトに問題が発生した場合に、どのように対応されましたか？／現在の職場で抱えている課題を教えてください。／これまでに直面した難題について教えてください。また、どのように解決しましたか？ | 「管理職は一つのスキルに特化している人材より、総合的に判断でき、さらにリーダーとして引っ張っていけるかの資質が問われます。」[pasona-50] | `episode` | common | no |
| S053 | 取引先などから理不尽な要求をされたときは、どのように対応しますか？ | 社内で人間関係のトラブルが起きたとき、どのように対処しましたか？／重要なプレゼンやコンペにはどのように挑みましたか？ | 「こうした点を確認することで、転職希望者のストレスの許容量や苦境を乗り越える精神的な柔軟性などのストレス耐性を見極められるでしょう。」[dsj-55] | `episode` | common | no |
| S054 | 業務負荷の高い仕事や責任の重責を果たしたとき、どのような事を心がけましたか？ |  | 「求職者が経験してきた対人関係での衝突や解決の難しい業務課題に対しての取り組みを具体的に聞く事で、ビジネス成熟度の把握に役立つでしょう。」[saponet-50] | `episode` | common | no |
| S055 | 業績不振を打破するために何をしましたか？ | その経験から今後に活かせることがありますか？ | 「商品や価格に問題を転嫁していないか見極めます。」[saponet-6] | `episode` | common | no |
| S056 | 部下とどのように接していますか？ | 部下をどのような方針で育成してきましたか？／部下や後輩の育成に当たり、意識したことや工夫したことは何ですか？／部下や後輩の育成を経験したことはありますか？ | 「社内全体に与える影響が大きいため、良好な人間関係を構築・維持できる人間なのかどうかを確認される質問です。」[jac-30] | `point` | common | no |
| S057 | 人を動かすには、何が必要だと思いますか？ | プロジェクトリーダーとしてのこだわりを教えてください。／社内のチームワークを良くするにはどうしたら良いと思いますか？ | 「管理者やリーダーとしての素養があるかを探るための質問です。」[ra-23] | `point` | common | no |
| S058 | 技術動向を知るために、どのように情報収集を行っていますか？ |  | 「最新の技術情報を習得する意欲があるかどうかを探るため、技術系の面接官がよく聞く質問です。」[ra-23] | `point` | common | no |
| S059 | 新しい業務に取り組む際、どのようにスキルを習得していきますか？ | 業務で得意なこと、苦手なことは何ですか？ | 「特に中途採用では即戦力として人材を採用するケースが多く、スキルや経験の有無が非常に重要な評価基準となります。」[dsj-75] | `point` | common | no |

### 人柄と価値観

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S060 | 仕事をするうえで、大切にしているものは何ですか？ | 仕事をする上で大切にしていることはありますか？／仕事をするうえで大切にしていることはありますか？ | 「採用担当者はこの質問から、応募者が仕事で何を重要視していて、どんな時にやりがいやモチベーションを感じるのかを知ろうとしています。」[mynavi-qa02] | `point` | common | no |
| S061 | あなたの仕事観を聞かせてください。 | あなたにとって仕事とは何ですか？／あなたにとって「仕事」とは何ですか？／あなたにとって仕事とは | 「あなたの仕事観が社風に合っているか、さらにどんなときにモチベーションを高めて活躍できるかを、知るための質問です。」[ra-23] | `point` | common | no |
| S062 | 仕事においてやりがいを感じるのはどんな時ですか？ | 仕事でやりがいを感じるのは具体的にはどのようなときですか？／どんな時に仕事のやりがいを感じますか？ | 「面接官はこの質問によって、応募者の仕事に対する価値観が、自社の評価制度や社風と合致しているかを見極めています。」[mynavi-qa13] | `point` | common | no |
| S063 | どのようなときに仕事へのモチベーションが上がりますか？ | 仕事のモチベーションを維持するために、心がけていることはありますか？／自分のモチベーションは何だと思いますか？／仕事で褒められてうれしかったことはなんですか？ | 「企業としては、働くうえで重視していること、仕事に対するモチベーションは何か、すぐに辞めてしまう可能性がありそうかなどを確認しています。」[pasona-50] | `point` | common | no |
| S064 | 営業ポリシーを教えてください。 |  | 「仕事に対する姿勢や誇り、そして高いモチベーションを持って働いているかを確認しています。」[ra-23] | `point` | common | no |
| S065 | 上司や同僚の方から見て、あなたはどのような人ですか？ | 上司や同僚から、どのように評価されていると思いますか？／周囲からどのような人だと言われますか？／ご自身の仕事ぶりや性格について、周囲からどのような評価を受けることが多いですか？ | 「「周囲からどう見られているか」を問う意図は、自分を客観的に理解できているか、自己評価と他者評価に一貫性があるかを判断することです。」[ma-teiban] | `point` | common | no |
| S066 | 自分自身をどのような人物であると考えていますか？ | 入社時と現在とでは、自分自身がどのように成長していると思いますか？ | 「自己紹介や長所・短所などの話題は、転職希望者が自身をどう捉えているのかを知るために欠かせません。」[dsj-55] | `point` | common | no |
| S067 | チームで仕事をするときに、どのような役割を任されることが多いですか？ | チームで仕事をした経験はありますか？／チームでの成功事例を教えてください。／個人とチーム、どちらで業務を進めるほうが得意ですか？ | 「業務に直接関係するスキルだけではなく、コミュニケーションスキルの有無も面接ではチェックする必要があります。」[dsj-75] | `point` | common | no |
| S068 | 業務上、上司と意見が合わなかった経験はありますか？ | メンバーと意見が対立した際、どのように話し合いを進めますか？／チームメンバーと意見が対立したとき、どう振る舞ったか／上司と後輩社員との意見が衝突したときに、あなたはどうやって落としどころを見つけるか | 「特に上長に当たる人物との関係性は、どのような職場においても成果に直結する要因となります。」[saponet-50] | `point` | common | no |
| S069 | 人間関係で困ったことがありますか？ |  | 「困った原因だけでなく、その経験を今後にどう活かせるかまで回答できる応募者であれば見込みがあります。」[saponet-6] | `point` | common | no |
| S070 | どのようなタイプの人が苦手ですか。 | 苦手なタイプはいますか？それはどのような人ですか？／苦手な相手と接するとき、どのようなことに気をつけていますか？／価値観が異なる人物と協力するときに心がけていることはありますか？ | 「応募者の性格を知るための鋭い質問です。」[ma-surudoi] | `point` | common | no |
| S071 | 前職あるいは今の職場でストレスを感じたのは、どんなときですか？ | 仕事をするうえでストレスを感じることはありますか？ モチベーションを維持する方法を教えてください／仕事ではどのような場面でプレッシャーを感じますか？／ストレスを感じたときの気分転換はどのようにしていますか？ | 「さまざまなストレスに向き合いながらパフォーマンスを発揮できるかどうかも、仕事への適性を測るには欠かせない要素となります。」[dsj-55] | `point` | common | no |
| S072 | 業務中に「怒り」を感じた経験はありますか？それはどのようなシーンで起こったことですか？ |  | 「求職者が経験してきた対人関係での衝突や解決の難しい業務課題に対しての取り組みを具体的に聞く事で、ビジネス成熟度の把握に役立つでしょう。」[saponet-50] | `point` | common | no |
| S073 | つまらない仕事を任された場合どうしますか？ | 誰もやりたがらずに担当者が決まらないタスクがあったらどうするか／つまらない仕事をどのようにこなしますか？ | 「採用担当者は、この質問からあなたが仕事の価値を自分で定義できる人物かチェックしています。」[mynavi-qa07] | `point` | common | no |
| S074 | 上司から受けた印象的なフィードバックはどのような内容でしたか？ | これまでに上司から指摘を受けて、一番心に響いたことは？ その後、どう行動を変えたか | 「求職者が経験してきた対人関係での衝突や解決の難しい業務課題に対しての取り組みを具体的に聞く事で、ビジネス成熟度の把握に役立つでしょう。」[saponet-50] | `point` | common | no |
| S075 | これまでの最高の上司と最低の上司はどのような方でしたか？ | 上司には、どのような業務関与をして欲しいですか？ | 「上司や同僚との関係性や業務上の立ち振る舞い方は、求職者の対人能力の推察にも役立つでしょう。」[saponet-50] | `point` | common | no |
| S076 | あなたにとって、理想的な職場環境や文化とはどのようなものだと思いますか？ | どのような職場環境で働きたいですか？／「こういう職場ではたらきたい」という具体的なイメージがあればお聞かせください／自由に選べるとしたら、どのような会社ではたらきたいですか？ | 「また、早期離職のリスクを見極めるには、「どんな環境であれば長くはたらけるか」という質問をすることも効果的です。」[dsj-55] | `point` | common | no |
| S077 | 今後のキャリアアップに向けて、今勉強していることはありますか？ | これから学びたいことや、身に付けたいスキルを教えてください／弊社で身につけたいスキルはありますか？／会社からの目標以外に、ご自身で立てていた目標はありますか？ | 「これは、あなたが向上心を持って仕事に取り組む人材かどうかを見極めるための質問です。」[mynavi-qa06] | `point` | common | no |
| S078 | 最近関心のあるニュースは何ですか？ | 業界の動向で、最近注目していることはありますか？／最近の関心ごとや感銘を受けたことを教えてください／最近仕事以外で関心のあるニュースは？ | 「採用担当者は、この質問からあなたの興味、価値観、志向、仕事への意欲、コミュニケーション能力を確認しています。」[mynavi-qa02] | `point` | common | no |
| S079 | 熱中している趣味はありますか？ | 休日はどのように過ごすことが多いですか？／趣味はありますか | 「この質問を通じて、あなたの好奇心の強さや物事への取り組み方、そしてオンとオフの切り替えが上手かといった人間性を見極めようとしています。」[mynavi-qa09] | `point` | common | no |

### 入社後

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S080 | 今後のキャリアプランをどのように描いていますか？ | 入社後のキャリアビジョンをお聞かせください／5年後、10年後、どのようなポジションに就いていたいと思いますか？／キャリアプランを教えてください | 「自社の人事制度や環境で、希望するキャリアが叶いそうか」「中長期的な視点を持ち、自律的に成長していく意欲があるか」[rn-teiban] | `career_plan` | common | yes |
| S081 | 将来の夢を聞かせてください。 | キャリア（人生）での目標を教えてください。／成功（理想の仕事）とはどのようなものですか？ | 「目的意識や将来設計を持っているか、それに基づく転職か否かを確認しています。」[ra-23] | `career_plan` | common | no |
| S082 | この職種の仕事をして、あなたは将来どうなりたいのですか？ |  | 「この質問は、あなたがキャリアチェンジをどれだけ本気で考えているかを見極める意図があります。」[mynavi-qa04] | `career_plan` | common | no |
| S083 | 入社したらどのようなことをやりたいですか？ | 入社したらどんな仕事がしたいですか？／弊社では、どのような業務に携わってみたいですか？／当社では具体的にどんな業務に携わってみたいですか？ | 「この質問は、求職者が描く入社後のビジョンを確認するために行われます。」[jac-30] | `after_joining` | posting | no |
| S084 | この事業をどのように成長させていきたいですか？ | この事業を将来どのように成長させていきたいですか？ | 「この質問の意図は、目の前のタスクをこなすだけでなく、事業全体の成長を自分事として捉え、長期的に利益をもたらす経営者的視点を持っているかを見極めることにあります。」[mynavi-qa13] | `after_joining` | posting | no |
| S085 | 転職を通じて、当社に期待することはどのようなことですか？ | 弊社ではどのような役割が求められていると思いますか？／具体的に弊社のどういった点に興味がありますか？／弊社のどのような点に魅力を感じましたか？ | 「このような質問で志望理由や自社に対して魅力を感じる点を聞くことにより、転職希望者が自社に求める条件と実際の状況がかけ離れていないかを判断できます。」[dsj-55] | `point` | posting | no |
| S086 | 今のあなたの課題は何ですか？ |  | 「この質問から、今の自分に足りない部分を把握できているか、また仕事に対してチャレンジ精神や前向きに取り組む貪欲（どんよく）さがあるかを見極めています。」[mynavi-qa12] | `point` | common | no |
| S087 | 希望業務に就けない場合、あるいは異動を命じられたらどうしますか？ | 業務が部門をまたぐ可能性がありますが、それは大丈夫でしょうか？／なぜ事務職を選んだのですか？総合職、他の職種への異動をどう思いますか？／希望していない部署への異動を命じられたらどうしますか？ | 「柔軟性や就職に対する本気度などを確認するために、面接担当者は仕事の内容に関わるシビアな質問を用意していることが多いものです。」[pasona-50] | `point` | posting | no |

### 条件と入社の意思

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S088 | 希望年収はどれくらいですか？ | 給与はいくらくらいを希望しますか？／希望年収はいくらですか？／ご希望の年収額はありますか？ | 「この質問の意図ですが、どんなに高いスキルを保有する求職者でも、希望年収が採用コストを大幅に超えるような場合、企業が採用することはできません。」[jac-30] | `salary` | common | yes |
| S089 | いつ頃、入社できますか？ | 入社可能時期はいつですか？／いつごろ入社できますか？／いつから働けますか | 「入社可能な時期を尋ねるのは、スケジュールの調整や引き継ぎなどにかかる時間を確認するためです。」[ma-teiban] | `start_date` | common | yes |
| S090 | 他の会社を受けていますか？ | 弊社の他に何社受けていますか？弊社の志望順位は何番目ですか？／他に応募しているところはありますか？／他に選考が進んでいる企業はありますか？ | 「この質問は、似たような企業を受けているかどうか、転職活動に自分なりの軸があるのかを確認するために行われることがあります。」[jac-30] | `other_applications` | common | yes |
| S091 | 内定を出した場合、入社していただけますか？ | 内定を出したら入社いただけますか？／内定を出したらご入社いただけますか？／複数の企業から内定があったらどうしますか？ | 「この質問は、志望度合いの高さを測る、もしくは採用したいと感じた応募者の入社意思を確認する、という目的があります。」[jac-30] | `point` | posting | no |
| S092 | 当社に入社できなかったらどうしますか？ | もし当社に落ちたらどこの企業にいきますか？ | 「問題改善能力、リスク管理能力について見極めます。」[saponet-6] | `point` | posting | no |
| S093 | 転勤が発生した場合は対応できますか？ | 応募いただいている職種は転勤の可能性もありますが、大丈夫ですか？／将来的には転勤もありえますが大丈夫ですか？／転勤できますか？ | 「この質問は、転勤に抵抗がないか、転勤に対して家族の理解があるか、を確認するために行われます。」[jac-30] | `terms` | common | no |
| S094 | 残業や休日出勤は可能ですか？ | 残業や休日出勤は大丈夫ですか？／休日出勤をお願いすることがありますが、ご対応は可能でしょうか？／突然の残業や休日出勤は大丈夫ですか？ | 「残業対応の可否に関する質問は、労働時間の許容範囲や仕事の向き合い方を確認するためのものです。」[ma-teiban] | `terms` | common | no |
| S095 | 勤務地の希望はありますか |  | 「勤務地の希望を尋ねられるのは、入社時の配属先を検討する材料に加え、転勤や異動に対応できるかを見極める狙いがあります。」[ma-teiban] | `terms` | common | no |
| S096 | かなりハードな仕事になりますが大丈夫ですか？ |  | 「採用担当者は、職務内容の理解度と仕事に対する意気込みを確認したいと考え、この質問をします。」[mynavi-qa08] | `terms` | posting | no |
| S097 | リモートワークについての経験や考え方について教えてください | 在宅勤務を希望しますか？／オンラインコミュニケーションについての経験やスキルについて教えてください／仕事とプライベートのバランスについて、どのような取り組みをしていますか？ | 「リモート希望の場合は、自宅で勤務を遂行するための自己管理能力を判断するような質問もよく聞かれます。」[pasona-50] | `point` | common | no |
| S098 | 現職を辞めるとなった際に、周囲の方から引き留められたらどうされますか？ |  | 「そのほか、現職ではたらきながら転職活動をしている人材に対しては、実際の転職意欲の高さを確認することもお勧めします。」[dsj-75] | `point` | common | no |
| S099 | 業務内容には体力を使う作業も含まれますが、問題ありませんか？ | 弊社ではたらくとなった場合に、何か不安な点はありますか？ | The sources state none | `point` | posting | no |

### 逆質問と結び

| ID | Question | Other wordings | Intent the source states | Template | Scope | Core |
|---|---|---|---|---|---|---|
| S100 | 最後に何か質問はありますか？ | 何か質問はありますか？／最後に、何か確認しておきたいことはありますか？／当社に聞いておきたいこと、確認したいことなどはありますか？ | 「入社に向けて求職者の不安材料を払拭するため」「自社への志望度を確認するため」「コミュニケーション能力を測るため」[ra-gyaku27] | `reverse_questions` | posting | yes |
| S101 | 最後に何か伝えておきたいことはありますか？ | 最後に言っておきたいことや、伝え漏れたことなどありますか？／最後に何か伝えたいことはありますか | The sources state none | `point` | posting | no |

## Checks

A check looks at the content of the memo after its points are sorted into the elements. Each check has a fixed question. The script procedure asks it once, and it closes when the memo gains the content or when the user answers このままにする. A closed check is listed in `settled` of the record. A check states what the memo holds and asks; it rates nothing.

| Key | Applies to | Finds | Question |
|---|---|---|---|
| `off_question` | all | The first point of the answer answers something other than the question. A guide gives the case of a question on what the person devised that is answered with a description of the duties [mynavi-ochita] | 質問は「{質問}」です。この質問にひと言で答えると、どうなりますか。 |
| `abstract` | all | A point claims an ability, a trait or an effort, and no point names an event behind it. Interviewers are told that such answers lack concreteness and to ask for specifics [dsj-caution, mynavi-renshu] | 「{要点}」と言える、実際の出来事を一つ教えてください。 |
| `no_figure` | `career_summary`, `leaving_reason`, `self_pr`, `strength_weakness`, `episode`, `failure` | A result, a scale or a circumstance is stated with a word of quantity and no figure. Interviewers ask for the scope, the degree of involvement and the figures of a result [saponet-rules, mf-mid]. A circumstance such as much overtime does not carry without its figure [jac-taishoku] | 「{要点}」について、数字で言える部分はありますか。件数、割合、金額、期間、人数などです。数字にできない場合は、何がどう変わったかを教えてください。 |
| `we_subject` | `career_summary`, `self_pr`, `strength_weakness`, `episode`, `failure` | A point on an action or a result has the team as its only subject. Interviewers narrow such an answer to the person's own part [dsj-caution, bj-star] | 「{要点}」のうち、ご自身が担当した部分はどこですか。 |
| `others_fault` | `leaving_reason`, `failure` | Every point on the cause names another person or the company. Guides and interviewers read this as putting the blame on others [rn-taishoku, mynavi-shippai, saponet-5]. For `failure`, the check also holds when `cause` has points and none of them states the user's own part | 「{要点}」について、ご自身の行動で変えられた部分や、原因になった部分はありましたか。 |
| `any_company` | `motivation` | No point of `why_company` names something of this company: its business, its product, its plan or a statement of its own. Interviewers are told that a general answer gives no reason for their company [dsj-caution, rds-shibo] | 「{要点}」は、同じ業界のほかの会社と比べたとき、この会社のどこに当たりますか。 |
| `job_requirement` | `weakness`, `strength_weakness` | The weakness names an ability that a requirement of the posting asks for. Guides advise against a weakness that hinders the work [rn-tansho, mynavi-tsuyomi] | 求人の要件に「{求人の記載}」とあります。短所として「{要点}」を話しますか。別の短所に変えますか。 |
| `stated_on_page` | `reverse_questions` | The posting check or the research report holds the answer to a question. Guides advise against asking what the posting or the company's site states [ra-gyaku, mynavi-gyaku] | 求人票または企業の資料に「{資料の記載}」とあります。「{要点}」の質問は残しますか。 |
| `terms_only` | `reverse_questions` | Every question is about pay, days off, overtime or benefits. Guides advise against questions on the terms alone [ra-gyaku] | 待遇のほかに、仕事の内容や入社後の役割について確かめたいことはありますか。 |
| `differs` | all | A point differs from a stored answer to another question, from a stored episode or from the user's documents: a reason to leave that the 志望動機 does not meet, a figure that differs, a plan that the posted job does not lead to. Interviewers ask where the reason to leave and the application connect [saponet-rules], and an answer that differs from the documents or from an earlier answer is read as not meant [pasona-50, jac-ochiru] | 「{もう一方の質問または書類}」では「{その記載}」、この回答では「{要点}」となっています。どちらに合わせますか。 |
| `confidential` | all | A point holds the name of a client, an amount or an unreleased matter of an employer (`references/episode-interview-rules.md`, Confidential items) | 「{要点}」は社外で話せる内容ですか。話せない場合は、代わりの言い方を教えてください。 |
| `no_future` | `self_intro` | No point says what the user wants to work on from now. The sheet closes the self-introduction with a short future part [doda-ws1]. The guides differ on whether a reason to apply belongs in a self-introduction [rn-jiko, type-jiko, pasona-50] | 自己紹介の最後に、今後取り組みたいことを一言添えますか。添える場合は、その内容を教えてください。 |
| `off_requirement` | `self_pr` | No point of `conclusion` or `reuse` names a skill or an experience that a requirement of the posting names [doda-ws2] | 求人の要件に「{求人の記載}」とあります。この要件に当たるご自身の経験やスキルはありますか。 |
| `one_skill_kind` | `self_pr` | Every skill that the points name is of one kind among the three of the sheet [doda-ws2]. `{種類}` takes one kind that the points lack: 専門の知識や技術, ほかの仕事でも活かせるスキル, or 人との関わりで発揮した力 | 「{要点}」のほかに、同じ出来事で発揮した{種類}はありますか。 |
| `aim_reason` | `leaving_reason` | No point says why the user came to want what `next` states [doda-ws3] | 「{要点}」を実現したいと思うようになったのは、なぜですか。きっかけになった経験があれば、あわせて教えてください。 |
| `no_experience` | `motivation` | No point tells what the user used, saw or looked up of the company's product or service [doda-ws4] | この会社の商品やサービスを、実際に使ったり見たりしたことはありますか。あれば、そのとき感じたことを教えてください。体験できない商品やサービスの場合は、取引先や導入事例を調べて感じたことでも構いません。 |
| `one_horizon` | `career_plan` | `vision` holds one horizon or none, and the sheet has three [doda-ws5] | 入社後の日々の働き方、3〜5 年後、5〜10 年後に分けると、それぞれどうなっていたいですか。答えられる範囲で構いません。 |
| `few_questions` | `reverse_questions` | The three `question_` elements and `reserve` hold fewer than five questions in all [doda-ws7]. `{n}` takes their count | 用意した質問は {n} 個です。面接の中で先に答えが出た場合に備えて、ほかに確かめたいことはありますか。 |
| `terms_question` | `reverse_questions` | One question is on the terms: pay, days off, overtime or benefits. Another question is on something else. On the sheet, the applicant takes a question on the terms out where possible [doda-ws7]. One that has to be asked is worded positively. The sheets leave that wording to the lecture | 「{要点}」は条件や福利厚生についての質問です。面接で聞きますか。聞く場合に言い方を変えたいときは、新しい言い方を教えてください。 |

## Self-checks

A self-check is a point that the user confirms after reading the script aloud. A sheet ends with such a list [doda-ws1 to doda-ws5, doda-ws7, doda-ws8]. The applicant works on the answer until every point holds. The script procedure sends the rows that apply to the template. The user answers with the numbers that hold, and the record keeps them in `read_aloud.confirmed` (`references/interview-script-format.md`, Reading aloud). Confirming a row is the user's act alone.

A check of the table above looks at the points before the script is written. A self-check is the user's own reading of the finished script.

| Key | Applies to | The user confirms |
|---|---|---|
| `on_point` | all | 質問されたことに答えている |
| `natural` | all | 声に出して読んで、自然に言える |
| `intro_appeal` | `self_intro` | 伝えたい経験やスキルを話している |
| `intro_linked` | `self_intro` | 過去、現在、今後の話がつながっている |
| `intro_topics` | `self_intro` | あとで聞いてほしい話題が入っている |
| `pr_required` | `self_pr` | 応募先で求められるスキルがあることを話している |
| `pr_two_kinds` | `self_pr` | テクニカル、ポータブル、ヒューマンのうち 2 種類以上のスキルが入っている |
| `pr_grounds` | `self_pr` | 数字や固有名詞、または仕事の進め方を根拠として話している |
| `pr_episode` | `self_pr` | 具体的な出来事を根拠として話している |
| `leave_aim` | `leaving_reason` | どうなりたいか、どう変わりたいかを話している |
| `leave_why` | `leaving_reason` | そうなりたいと思った理由を話している |
| `leave_not_here` | `leaving_reason` | 今の（前の）職場では実現できない理由を話している |
| `leave_confirmed` | `leaving_reason` | 実現できないことを確かめた経緯を話している |
| `motive_research` | `motivation` | 企業研究で分かったことが入っている |
| `motive_only_here` | `motivation` | この会社を選ぶ理由が、この会社にしかない点に基づいている |
| `motive_link` | `motivation` | この会社と自分の経験との接点が入っている |
| `plan_horizons` | `career_plan` | 日々の働き方、中期、長期の姿がはっきりしている |
| `plan_mid` | `career_plan` | 中期の姿を具体的に話している |
| `plan_purpose` | `career_plan` | そうなりたい目的を話している |
| `plan_means` | `career_plan` | 実現する手段を話している |
| `ask_looked_up` | `reverse_questions` | 自分で調べれば分かることは外してある |
| `ask_own` | `reverse_questions` | 本当に聞きたいことを挙げている |
| `ask_terms` | `reverse_questions` | 条件や福利厚生の質問は外すか、前向きな言い方に直してある |

## Final checklist

The last sheet of the course gathers the check lists of the others into one list [doda-ws9]. `scripts/interview_status.py --checklist` prints it for one scope from the stored files. One row of the table below is one item of that list. `Questions` holds the ids of the catalog questions whose answer serves the item. They are tried in this order, and the first with a script is taken.

| Item | Questions |
|---|---|
| 自己紹介 | S001 |
| 自己PR | S036 |
| 転職理由 | S006 |
| 志望理由 | S019 |
| 将来ビジョン | S080, S083 |
| 企業への質問 | S100 |

On the sheets, 将来ビジョン is the plan after joining the company applied to [doda-ws5]. Their practice question for it has the wording of S083 [doda-ws8]. S080 comes first: its template holds the horizons, the purpose and the means of the sheet.

## Questions the catalog leaves out

The sources print these questions, and the catalog holds no row for them.

| Question the sources print | Reason |
|---|---|
| 給与はどれくらいもらっていますか？ [ra-23] | The current pay is never asked for by this skill (`SKILL.md`, principle 6). A user who wants a script for it names the question, and it becomes a question of the user's own |
| 転職することに、ご家族は賛成していますか？ [ra-23, en-kazoku] | The family is among the matters that the guidance on fair hiring tells employers to stay away from [mhlw-kosei] |
| 尊敬する人は？ [ma-sonkei] | 尊敬する人物に関すること is among the same matters [mhlw-kosei] |
| 友人は何人いますか？ [ma-surudoi] | The answer is no matter of the work, and the source states no more than a wish to grasp the person |
| 学生時代頑張ったこと [type-answer] | The material is the working career. A user with little working experience names the question as one of the user's own |
| 当社の株価を知っていますか？ [ma-surudoi] | The answer is a fact to look up and no script |

The Ministry lists the matters that have no bearing on aptitude and ability: matters the person is not responsible for, such as the 本籍・出生地, the family, the housing and the home environment, and matters that are free by right, such as the religion, the party supported, the 人生観・生活信条, the person respected, the thought, union and social movements, and the newspapers and books read [mhlw-kosei]. A person who is asked such a question can consult the nearest ハローワーク or the prefectural labour bureau [mhlw-seekers]. The script procedure writes no script for a question on one of these matters, and it states this reason with the two sources. The question table of a posting puts such a question under 練習に使わない質問 (`references/interview-questions.md`, Questions left out of the practice).

## The questions of the question table

The preparation for one posting takes its common questions from `references/interview-questions.md` (C01 to C17). A row of a question table whose source is one of them uses the template of the question below.

| Question table | This catalog |
|---|---|
| C01 | S001 |
| C02 | S002 |
| C03 | S006 |
| C04 | S019 |
| C05 | S007 |
| C06 | S042 |
| C07 | S043 |
| C08 | S045 |
| C09 | S044 |
| C10 | S036 |
| C11 | S040 |
| C12 | S065 |
| C13 | S080 |
| C14, C15 | S083 |
| C16 | S077 |
| C17 | S100 |

A question of a question table that comes from the company's own pages or from an interview report keeps its `Q` id and takes the template of the catalog question nearest to it, or `point`.

## Sources

Read on 2026-12-13. A date is the latest one the page shows. `(metadata)` marks a date that the page carries in its metadata only.

The pages of マイナビ HUMAN CAPITAL サポネット, doda人事ジャーナル, BizReach withHR and マネーフォワード クラウド給与 are written for interviewers. Their statements are what interviewers are told to look for.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| saponet-50 | マイナビ HUMAN CAPITAL サポネット | 中途採用面接で聞くべき厳選質問集［50選］｜面接官の心得 | 2022-11-09 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_50-interview-questions_210611.html |
| saponet-6 | マイナビ HUMAN CAPITAL サポネット | 定番外の質問を用いた中途採用者の見極めポイント （中途採用・面接官講座 第6回） | 2015-05-11 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_identifying-talent_150511.html |
| dsj-55 | doda人事ジャーナル | 【質問シート付】中途採用の面接で使える質問例55選！面接成功のポイントも解説 | 2025-05-27 | https://www.dodadsj.com/content/20250527-mid-career-interview-questions/ |
| dsj-75 | doda人事ジャーナル | 採用面接で使える質問75選！人材を見極める質問例を一覧で紹介【面接質問シート付】 | 2025-10-29 | https://www.dodadsj.com/content/20221228_interview-question/ |
| bizreach-hr | BizReach withHR（法人向けビズリーチ、採用側向け） | 中途採用面接において面接官が行うべき質問とは？ 注意点も紹介 | 2025-09-10 | https://media.bizreach.biz/14761/ |
| rds-teiban | リクルートダイレクトスカウト | 転職の面接でよく聞かれる質問と回答例・事前準備を解説 | 2024-02-07 | https://directscout.recruit.co.jp/contents/article/4330 |
| ra-teiban | リクルートエージェント | 面接でよく聞かれる質問と回答例を徹底解説 | 2026-08-12 | https://www.r-agent.com/guide/?p=14916 |
| pasona-50 | パソナキャリア | 転職活動の面接でよく聞かれること50の質問と回答例 | 2025-11-28 | https://www.pasonacareer.jp/article/standard/ |
| rh-common | ロバート・ハーフ | 転職の面接対策｜自己紹介から逆質問まで、よく聞かれる質問と回答例 | undated page | https://www.roberthalf.com/jp/ja/insights/landing-job/common-questions |
| hw-taisaku | 厚生労働省 山形労働局・ハローワーク（本文に「ハローワーク米沢」） | 面接対策（PDF, 9ページ） | undated page | https://jsite.mhlw.go.jp/yamagata-hellowork/content/contents/002350381.pdf |
| saponet-5 | マイナビ HUMAN CAPITAL サポネット | 定番質問を用いた応募者を見極めポイント（中途採用・面接官講座 第5回） | 2015-04-06 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_identifying-talent_150406.html |
| ma-teiban | マイナビ転職エージェント | 転職の面接で聞かれることとは？よくある定番の質問26選と回答のポイント | 2026-10-07 | https://mynavi-agent.jp/knowledge/interview/1517.html |
| mynavi-renshu | マイナビ転職 | 面接練習は必要？一人でできる面接対策のやり方を解説 | 2025-10-29 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/03/ |
| ra-jiko | リクルートエージェント | 面接の自己紹介｜押さえるポイントと好印象につなげる例文を紹介 | 2026-08-11 | https://www.r-agent.com/guide/article8600/ |
| type-jiko | type転職エージェント | 面接の自己紹介で好印象を！ポイントと回答例【例文付き】 | 2019-04-01 | https://type.career-agent.jp/knowhow/self_introduction.html |
| rn-jiko | リクナビNEXT | 【例文あり】転職面接の自己紹介のOK・NG例｜話し方のコツも紹介 | 2026-07-10 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/001/ |
| rn-teiban | リクナビNEXT | 面接で聞かれる6つの質問。回答例と面接担当者のアドバイスを紹介 | 2026-07-01 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/ |
| type-answer | type（転職サイト） | 中途面接でよく聞かれる質問と回答例集 - 転職完全マニュアル | undated page | https://type.jp/s/manual/interview/answer.html |
| ra-taishoku | リクルートエージェント | 面接で退職理由を聞かれたら？ケース別の例文と答え方を解説 | 2026-08-11 | https://www.r-agent.com/guide/article9674/ |
| ma-tenshoku | マイナビ転職エージェント | 面接での転職理由の答え方｜好印象を与える伝え方と例文を理由別に解説 | 2026-08-05 (metadata) | https://mynavi-agent.jp/knowhow/interview_method/questions/08.html |
| rn-taishoku | リクナビNEXT | 面接で退職理由・転職理由を聞かれたらどう答える？ポジティブな伝え方のコツと退職理由別の回答例 | 2026-07-02 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/006/ |
| jac-taishoku | JAC Recruitment | 転職面接で「退職理由」をポジティブに言い換えるには？ | 2026-10-05 | https://www.jac-recruitment.jp/market/knowhow/interview/taishoku-riyu/ |
| jac-30 | JACリクルートメント | 転職面接でよく聞かれる30の質問一覧と回答例 | 2026-10-26 | https://www.jac-recruitment.jp/market/knowhow/interview/question/ |
| mf-mid | マネーフォワード クラウド給与 | 中途採用の面接質問集 応募者の本音と即戦力度・定着性を見抜く質問のコツ | 2026-03-31 (metadata) | https://biz.moneyforward.com/payroll/basic/108599/ |
| rn-shibo | リクナビNEXT | 面接での志望動機・志望理由の伝え方┃好印象を与えるポイントと回答例文 | 2026-03-23 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/040/ |
| en-shibo | エン転職 | 面接の志望動機は何を話せばいい？コツや回答例、文字数などを解説！ | undated page | https://employment.en-japan.com/tenshoku-daijiten/10111/ |
| mynavi-shibo | マイナビ転職 | 面接での志望動機・志望理由の答え方【例文あり】 | 2026-08-27 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/57/ |
| rds-shibo | リクルートダイレクトスカウト | 転職の面接で志望動機を伝える際のポイントと注意点を解説【回答例つき】 | 2024-04-16 | https://directscout.recruit.co.jp/contents/article/5855 |
| ra-tsuyomi | リクルートエージェント | 転職の面接で強みを聞かれたら？強み一覧と自己PR例文34選 | 2026-08-11 | https://www.r-agent.com/guide/article655/ |
| rn-pr | リクナビNEXT | 転職の面接で使える「自己PRの伝え方」＜例文つき＞ | 2025-01-23 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/043/ |
| hw-point | 厚生労働省 山形労働局・ハローワーク | 表題なしの面接ポイント資料（PDF, 2ページ。冒頭「選考において、面接は大変重要です。以下のポイントを押さえて臨みましょう」） | undated page | https://jsite.mhlw.go.jp/yamagata-hellowork/content/contents/002148443.pdf |
| rn-tansho | リクナビNEXT | 面接で使える短所の回答例｜ポジティブに変換する伝え方のコツ、ふさわしい短所の見つけ方など | 2026-03-19 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/002/ |
| type-chotan | type転職エージェント | 【例文付き】面接で長所・短所を聞かれたときの正しい答え方、NG回答も解説 | 2023-09-29 | https://type.career-agent.jp/knowhow/selection/strengths_weaknesses.html |
| mynavi-chotan | マイナビ転職 | 【例文一覧】長所・短所を面接で回答するコツや伝え方、NGポイント | 2025-11-21 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/05/ |
| rn-seikou | リクナビNEXT | 転職の面接で「成功体験」を聞かれたら？答え方とない場合の対処法 | 2026-03-05 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/012/ |
| ma-seikou | マイナビ転職エージェント | 【例文あり】転職の面接で「成功体験」を聞かれたら？答え方と注意点を解説 | 2026-12-07 | https://mynavi-agent.jp/knowledge/common/1317.html |
| rn-shippai | リクナビNEXT | 失敗談の伝え方｜転職面接で効果的に伝えるためのコツと例文 | 2026-03-05 | https://next.rikunabi.com/tenshokuknowhow/mensetsu/interview/017/ |
| ra-shippai | リクルートエージェント | なぜ面接で失敗談を聞かれるの？理由や答え方のポイント、注意点を解説【例文付き】 | 2026-08-11 | https://www.r-agent.com/guide/article25210/ |
| mynavi-shippai | マイナビ転職 | 面接で失敗談を聞かれた時の答え方｜質問の意図・伝え方のコツ・失敗談の回答例を紹介 | 2025-03-27 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/23/ |
| jac-shippai | JAC Recruitment | 転職面接で「失敗談」を聞く意図と回答例を解説 | 2026-11-09 | https://www.jac-recruitment.jp/market/?p=56444 |
| rn-vision | リクナビNEXT | キャリアビジョンとは┃具体的な考え方、面接での答え方のコツ、例文など | 2026-08-06 | https://next.rikunabi.com/tenshokuknowhow/archives/53668/ |
| ra-plan | リクルートエージェント | キャリアプランとは？考え方のポイントと年代・職種別の例文、面接の答え方を解説 | 2026-08-11 | https://www.r-agent.com/guide/start/16038/ |
| ra-gyaku27 | リクルートエージェント | 面接での逆質問例27選！効果的なアピールにつながる質問例と注意点 | 2026-08-12 | https://www.r-agent.com/guide/article15023/ |
| type-gyaku | type転職エージェント | 面接の逆質問は事前準備しよう！ 目的別例文とNGパターンを紹介 | 2022-12-12 | https://type.career-agent.jp/knowhow/selection/reverse_question.html |
| rn-gyaku | リクナビNEXT | 転職面接での逆質問リスト22選（例文付き）、面接を最後まで上手にアピールする方法 | 2026-07-22 | https://next.rikunabi.com/tenshokuknowhow/archives/926/ |
| jac-gyaku | JACリクルートメント | 転職面接の逆質問例と回答ポイント｜「何か質問はありますか？」への対策 | 2026-10-05 | https://www.jac-recruitment.jp/market/knowhow/interview/gyaku-shitsumon/ |
| ma-renshu | マイナビ転職エージェント | 面接に練習は必要？1人でもできるやり方や回数について解説します。 | 2026-12-07 (metadata) | https://mynavi-agent.jp/knowledge/interview/1535.html |
| jac-nenshu | JAC Recruitment | 転職で希望年収はどう伝えるのが良い？答え方やよくあるパターン | 2026-05-25 | https://www.jac-recruitment.jp/market/knowhow/annual-income/jobchange-annual-income/ |
| ra-nenshu | リクルートエージェント | 転職で希望年収を聞かれたら？面接や履歴書での伝え方と例文、希望年収の決め方を解説 | 2025-09-18 | https://www.r-agent.com/guide/article11673/ |
| ma-itsukara | マイナビ転職エージェント | 面接で「いつから働けますか」と聞かれたら？質問の意図と最適な答え方 | 2026-10-13 (metadata) | https://mynavi-agent.jp/knowledge/interview/1815.html |
| jac-itsukara | JAC Recruitment | 転職面接での「いつから働けますか」の回答方法を解説 | 2026-08-24 | https://www.jac-recruitment.jp/market/knowhow/interview/interview-itukara/ |
| mynavi-tasha | マイナビ転職 | 正直に伝えるべき？面接で「他社の選考状況」を聞かれた時の答え方 | 2025-08-07 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/63/ |
| ra-tasha | リクルートエージェント | 面接で「他社の選考状況」を聞かれたらどう答える？回答例とポイントを徹底解説 | 2023-02-28 | https://www.r-agent.com/guide/?p=17672 |
| ra-23 | リクルートエージェント | 不意の質問に慌てない！転職の面接で聞かれる質問23 | 2026-08-14 | https://www.r-agent.com/guide/article2823/ |
| ma-surudoi | マイナビ転職エージェント | 【回答例あり】面接で聞かれる鋭い質問例20選！高評価を得る逆質問も紹介 | 2026-01-08 | https://mynavi-agent.jp/knowledge/interview/1572.html |
| mynavi-qa02 | マイナビ転職 | 第二新卒・20代や経験が浅い方への質問 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa02/ |
| mynavi-qa06 | マイナビ転職 | ブランク（空白・離職期間）がある、正社員経験が少ない方向けの面接質問と回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa06/ |
| mynavi-qa05 | マイナビ転職 | 中小企業やベンチャー企業の面接でよくある質問と回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa05/ |
| mynavi-qa04 | マイナビ転職 | キャリアチェンジ希望の方への質問 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa04/ |
| mynavi-niji | マイナビ転職 | 二次面接で聞かれること、回答例、逆質問｜通過のための対策法を紹介 | 2025-07-17 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/61/ |
| ra-tansho | リクルートエージェント | 転職の面接で短所を言い換える方法とは？ 例文と注意点を解説 | 2026-08-13 | https://www.r-agent.com/guide/article1686/ |
| mynavi-qa12 | マイナビ転職 | 異業種や未経験業界に転職希望の方への質問 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa12/ |
| mynavi-ichiji | マイナビ転職 | 一次面接で聞かれること＆回答例｜通過率や面接官の意図、逆質問も紹介 | 2025-07-28 | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/62/ |
| mynavi-qa13 | マイナビ転職 | 最終面接（役員面接）でよく聞かれること｜内定に近づく質問の回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa13/ |
| mynavi-qa07 | マイナビ転職 | 転職回数が多い方への面接質問と回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa07/ |
| mynavi-qa09 | マイナビ転職 | 内定を視野に入れた質問と回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa09/ |
| mynavi-qa08 | マイナビ転職 | 面接での「答えにくい質問」の回答例 | 2026-04-21 | https://tenshoku.mynavi.jp/knowhow/mensetsu/qa08/ |
| mynavi-ochita | マイナビ転職 | 面接に落ちた…原因と対策、どう気持ちを切り替える？ | 2026-07-21 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/60/ |
| dsj-caution | doda人事ジャーナル（旧 d's JOURNAL、パーソルキャリア・採用側） | 面接官必見！一見好印象でも“要注意”な回答例と見極め・深掘りポイント | 2023-09-15 | https://www.dodadsj.com/content/230915_answers_that_require_attention/ |
| saponet-rules | マイナビ HUMAN CAPITAL サポネット | 面接官必須の心得5原則｜中途採用の成功率UPのための面接準備と進行のコツ | 2025-10-17 | https://saponet.mynavi.jp/column/detail/ty_saiyo_t03_t10_interviewer-5-rules_251017.html |
| bj-star | Business Journal「RECRUIT STRATEGY JOURNAL」 | 「面接映え」と「入社後の活躍」はなぜずれるのか…STAR面接とAIによる回答分析で評価を標準化する | 2026-10-16 | https://biz-journal.jp/recruit-strategy/pickup-news/post_337327.html |
| mynavi-tsuyomi | マイナビ転職 | 面接で「強み・弱み」を聞かれた時の答え方｜職種別の回答例で好印象に！ | 2026-04-03 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/14/ |
| ra-gyaku | リクルートエージェント | 「最後に質問はありますか？」に対する内容別の答え方とNG例 | 2023-05-22 | https://www.r-agent.com/guide/?p=612 |
| mynavi-gyaku | マイナビ転職 | 面接の逆質問42例【一次・二次・最終で使える】内定を引き寄せる答え方 | 2026-09-10 (metadata) | https://tenshoku.mynavi.jp/knowhow/mensetsu/guide/17/ |
| jac-ochiru | JAC Recruitment | 転職面接で落ちるときに考えられる理由と対策を解説 | 2026-09-28 | https://www.jac-recruitment.jp/market/?p=58210 |
| en-kazoku | エン転職（転職Q&A） | 面接で、家族について質問されるのはなぜ？ | undated page | https://employment.en-japan.com/qa_72_3050/ |
| mhlw-kosei | 厚生労働省 | 公正な採用選考の基本 | undated page | https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/koyou/newpage_56780.html |
| ma-sonkei | マイナビ転職エージェント | 面接で尊敬する人を聞かれる理由と正しい回答【例文あり】 | 2024-04-12 | https://mynavi-agent.jp/knowledge/interview/1523.html |
| mhlw-seekers | 厚生労働省（公正採用選考特設サイト） | 求職者の皆様へ | undated page | https://kouseisaiyou.mhlw.go.jp/jobseekers.html |
| doda-jiko | doda（パーソルキャリア） | 面接での正しい自己紹介の仕方と回答例文 | undated page, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/001.html |
| doda-keireki | doda（パーソルキャリア） | 面接で「職務経歴」を質問されたときの正しい答え方と回答例文 | undated page, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/002.html |
| doda-teiban | doda（パーソルキャリア） | 面接で必ず聞かれる5つの質問～回答例文と準備のポイント～ | 2026-09-14, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/ |
| doda-tenshoku | doda（パーソルキャリア） | 面接で転職理由（退職理由）を質問されたときの 正しい答え方と回答例文 | undated page, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/003.html |
| doda-shibo | doda（パーソルキャリア） | 面接で志望動機・志望理由を質問されたときの正しい答え方と回答例文 | undated page, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/004.html |
| doda-pr | doda（パーソルキャリア） | 面接で自己PRを求められたら？正しい答え方と回答例文 | undated page, read 2026-12-15 | https://doda.jp/guide/mensetsu/interview/009.html |
| doda-ws1 to doda-ws9 | doda（パーソルキャリア） | 面接力アップ講座 ワークシート【1】〜【9】. The digit of a key is the number of the sheet | undated, read 2026-12-15 | Word files from the user. The sheets have no public page |
