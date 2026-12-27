# Rules of the episode interviews (episode-interview-rules)

The canonical rules that the two episode interviews share: the organisation procedure (`references/procedure-episode-organize.md`) and the deep-dive procedure (`references/procedure-episode-deep-dive.md`). The procedures hold the wording of their questions. This file holds how a question goes out, how an answer is taken and stored, and what keeps the interview short for the person interviewed. The rules live here only and are not copied into the procedures.

## The size of one sitting

The burden of an interview has four sources: its length, the effort it asks for, the stress it causes and how often it comes [bradburn-1978]. It is no fixed property of the task. It is what the person perceives, and low motivation, a hard recall task and a demanding request each add to it [yan-2015]. The rules below keep each sitting small, lower the effort of recall and let the user leave at any point without losing an answer.

| Rule | In the organisation procedure | In the deep-dive procedure |
|---|---|---|
| One unit per sitting | In the inventory, one job: one message. After it, one episode: one account and five questions at most | One round: five questions at most. In the last round, one action: three questions at most |
| The count comes first | 「あと {n} 点だけ伺います。」 before the first question | 「{label}について、{n} 問伺います。」 at the start of a round |
| A stored result after each unit | The rows of the job in `candidates.md`, and the record of the episode | The record with the round added |
| What follows a unit | The next candidate and then the next job, without a question. One line says what comes next and that 中断 stops | The user chooses the next round or the end |

- **The count stated is the count asked.** A question is never added after the count has been given, apart from the one probe an answer may draw (see "Probes"). The longer the stated length of a web survey, the fewer people started and completed it [galesic-2009].
- **No counter on each question.** No message carries a mark such as 「2/4」. In a meta-analysis of 18 experiments, a progress indicator that moved at a constant pace did not lower the drop-off rate [villar-2013].
- **Each unit is of use on its own.** When a long questionnaire was split into two parts, 50.7% of the people invited to the second part completed it [andreadis-2020]. A unit therefore ends with a record that every later procedure can read as it is, and no unit depends on a later one.
- **The questions of the highest use come first.** The user may stop after any unit. The frame of the episode therefore comes before the deep dive, and the decisive action comes before the other actions. In a web survey the answers to later questions were faster, shorter and more uniform [galesic-2009]. Two chat interviews of 20 to 30 minutes found no such decline [xiao-2020, chopra-2023], so the order rests on the user's freedom to stop and not on tiredness alone.
- **The procedure chooses the way of working.** The procedures set the order of the candidates and the unit of the questions. They also set what follows one record. Each choice is stated in one line. The user changes it at any time by saying so. A question to the user asks about the work.
- **A known answer is never asked.** Before each question, read the answers file and the record. Skip a question whose answer they already hold. Its field takes that answer (`references/question-protocol.md`, Check before asking). The organisation procedure also reads the period quotation of the map row and the candidate's own sentence. A value that they state is recorded without a question (`references/procedure-episode-organize.md`, Values from the documents). The people who used the skip button in chat interviews led by an AI were all in interviews where the AI asked follow-up questions up to its limit [guven-2026].
- **A document saves recall.** A sentence of the user's own document turns a question of recall into one of recognition [jackle-2006]. The inventory and the cue lines of the organisation procedure quote such sentences word for word. A shown value that is false is often left uncorrected [eggs-2015]. The question therefore still goes out after each cue. A value recorded without a question is marked in the record that the user corrects.
- **The purpose is said once.** The first message of a sitting says in one sentence what the answers are for. A statement of why an answer matters raised the share of people who answered an open question from 57.7% to 76% [chaudhary-2016]. It is not repeated on each question, which would add to the burden [chaudhary-2016].
- **A follow-up question is worth its cost.** In interviews led by an AI, the full interview with its follow-up questions yielded 5.9 coded reasons for each person, against 2.3 from the first answer alone [chopra-2023]. The deep dive is therefore kept, and it is cut into rounds.

## What the user can always answer

Three answers are accepted for every question of both interviews. The first message of a sitting states them, and no later message repeats them.

| Answer | Meaning | What the main session does |
|---|---|---|
| 覚えていない | The user does not recall it | Sets the field to `null` and adds its key to `not_recalled`. The question is closed and is never asked again |
| あとで | The user wants to answer later | Leaves the field `null` and outside `not_recalled`. The question stays open, and a later sitting asks it |
| 中断 | The user wants to stop now | Stores what has arrived, writes the record when the procedure has one to write, and closes with the paths and the request that continues the work |

- 該当なし is accepted for an angle of the deep dive, with the effect of 覚えていない.
- The first message says that 覚えていない is welcome. People assume that such an answer is not wanted unless they are told so, and people encouraged to give it made fewer errors [scoboria-2013]. The option to withhold an answer raised the accuracy of what was reported by 19 percentage points, at a cost of 3 points in the amount reported [koriat-1996].
- An answer can take any form: spoken wording, bullet points, one sentence or a long paragraph. No answer is sent back for its form, its length or its typing errors.
- Text entered by voice is taken as it arrives, and the first message of the organisation procedure says so. Speech was about 2.9 times as fast as a phone keyboard for short messages [ruan-2017], and spoken answers to open questions were longer than written ones [gavras-2022]. Voice is never required: when a survey required spoken answers, 45% dropped out, against 13% with written answers [gavras-2022].
- A user who writes a correction to an earlier answer at any point gets it appended to the answers file, and the field is changed.

## The unit of the questions

The questions go out in the block form. The first message of a session that holds two or more questions says so in one line above them: 「質問は 1 通に 3 問までまとめてお送りします。1 問ずつがよい場合は、そのようにお伝えください。」 The user changes the form at any time by saying so. The chosen form holds for the rest of the session.

- **Single form.** Each message holds one question, as `references/question-protocol.md` prescribes for an answer in free text. It goes out when the user asks for it. Survey items shown one at a time left 7.2% of the data missing. The figure for items shown all at once was 13.8% [nosek-2012].
- **Block form, the default.** The open questions of one unit go out as numbered lines under a first line that gives the unit. One message holds three questions at most so that it fits the screen of a phone. A unit with four or five open questions takes two messages. The second goes out after the answer to the first. The user answers by number. It saves round trips. After the answer each field left open by it gets its single question once in a message of its own. The block form then ends with the same fields filled as the single form.

A block message takes this form:

```text
結果の裏付けについて、3 問伺います。番号を付けてお答えください。
1. 目標を達成できたかどうかは、何をもって判断する決まりでしたか。
2. その結果のうち、ご自身の行動が直接つながった部分はどこですか。ほかのメンバーが担った部分とあわせて教えてください。
3. その結果を受けて、上司や同僚、関係者からは実際にどんな言葉をかけられましたか。
```

## Storing an answer

- Each answer is appended to `{episode id}.answers.md` when it arrives, as the user wrote it: the wording, the figures and the symbols unchanged, one answer per paragraph. The question text is left out. A choice made in an AskUserQuestion is left out as well, apart from a theme or a correction the user wrote through Other.
- A sentence of a document or of the memo that fills a field is appended as a quotation line before the field is filled (`references/episode-format.md`). A sentence that the user confirmed after a cue line is appended before the reply.
- A piece of work that an answer names and that no row of `candidates.md` holds is appended there as a new row, in the user's words. No question goes with it. An answer about one piece of work often names another, and the inventory grows from it (`references/procedure-episode-organize.md`, Step 1).
- The record is written at the end of each unit and on 中断. It takes every figure, Latin word, katakana word and name from the answers file in the user's form, and `scripts/validate_episode.py` checks it.
- A session that ends without 中断 loses no answer. The next session reads the answers file and the record, takes each paragraph the record does not yet reflect as the answer to the question it fits, and goes on at the first open question.

## Probes

The probes in the table answer two faults. Each probe is used once per answer, in a message of its own, in both forms.

| Fault in the answer | Probe |
|---|---|
| The subject is 「私たち」 | 「私たち」とおっしゃった中で、ご自身が担当した部分はどこですか。 |
| A general statement, or a hypothetical | そのとき実際に取った行動を、具体的な場面を一つ挙げて教えてください。 |

The Behavioral Event Interview script holds both probes [bei]. The critical incident technique requests what happened in one incident [ecit]. A layer of an action and an angle are questions about fields of their own. They are no repeat of a probe.

## Conduct of the interviewer

- A read-back repeats the user's words.
- After an answer, the next message is the next question. The procedures add no praise and no agreement [confab-2023].
- No message rates an answer, compares it with another person's, or says what an employer wants to hear.
- No message calls the content of the user's documents complete. The documents hold an outline, and the inventory asks for the work they leave out.
- Under Principle 8 of `SKILL.md`, a reply fits the screen of a phone. Lists have one short line for each item. A wide table is shown when the user asks for it.
- A reply follows Principle 9 of `SKILL.md`. It refers to an episode and a candidate by its content in a few words. A row of the career map is referred to the same way. The id can stand in brackets after it.
- A question states no figure, name or detail that the user has not said and that the user's documents lack. A cue line quotes a document word for word and names it. A paraphrase or a value the document lacks is never shown as a cue. Supplied details and confirmatory feedback raise false reports [confab-2023, implant-2023].
- A question answered 覚えていない is closed. Pressing for an answer invites a guess [ci-meta]. In a field experiment of structured interviews, follow-up probes went with more faking [faking].
- The interviews never request the current salary. The user's documents and answers may state it, and the files keep them as given.

## Confidential items

Each procedure asks once per sitting for the names, amounts and unreleased matters that the user withholds outside the company, with the wording to use in their place. The items go into `confidential` of the record, and the notes for a posting replace them. Recruiters warn against disclosing confidential matters of an employer [amazon-mistakes, crex].

## Sources

The rows from amazon-mistakes to faking were read on 2026-12-08 and 2026-12-10. The rows from eggs-2015 to implant-2023 were read on 2026-12-12. The rows from galesic-2009 to jackle-2006 were read on 2026-12-13. A date is the one the page or the paper states. For a row marked abstract only, the abstract was read and the full text was not.

| Key | Publisher | Title | Date | URL |
|---|---|---|---|---|
| amazon-mistakes | Amazon (About Amazon) | 6 things you should never do in an Amazon job interview | 2024-10-07 | https://www.aboutamazon.com/news/workplace/amazon-job-interview-mistakes |
| bei | Public Impact / Opportunity Culture | Behavioral Event Interview Script and Notetaker Script | 2026 | https://docs.google.com/document/d/1IU6LooLR_QYt69bEu5RCDI13nvTYlYxwsuVBzCiAbjs/export?format=pdf |
| ci-meta | Psychology, Public Policy, and Law | The Cognitive Interview: A meta-analytic review and study space analysis of the past 25 years | 2010 | https://repository.royalholloway.ac.uk/items/2f9938b0-c01b-7310-9ec8-e0aee92c9d17/9/Memon_Meissner_et_al_2010.pdf |
| ecit | Canadian Journal of Counselling and Psychotherapy | Using the Enhanced Critical Incident Technique in Counselling Psychology Research | 2009 | https://journalhosting.ucalgary.ca/index.php/rcc/article/download/58863/44332 |
| crex | CREX | 転職活動の守秘義務はどこまで?面接で話していいことの具体例 | undated page | https://crexgroup.com/ja/tenshoku/career-preparation/jjob-change-confidentiality-guide/ |
| faking | Purdue University | Essays on faking in the employment interview | 2005 | https://docs.lib.purdue.edu/dissertations/AAI3210738 |
| eggs-2015 | Survey Research Methods (Eggs and Jäckle) | Dependent Interviewing and Sub-Optimal Responding | 2015 | https://ojs.ub.uni-konstanz.de/srm/article/view/5860/5602 |
| confab-2023 | Memory | Factors affecting the forced confabulation effect: a meta-analysis of laboratory studies | 2023 | https://doi.org/10.1080/09658211.2023.2185931 |
| implant-2023 | International Journal of Clinical and Health Psychology | Implanting rich autobiographical false memories: Meta-analysis for forensic practice and judicial judgment making | 2023 | https://doi.org/10.1016/j.ijchp.2023.100386 |
| galesic-2009 | Public Opinion Quarterly 73(2) (Galesic & Bosnjak), abstract only | Effects of Questionnaire Length on Participation and Indicators of Response Quality in a Web Survey | 2009 | https://academic.oup.com/poq/article-lookup/doi/10.1093/poq/nfp031 |
| bradburn-1978 | ASA Proceedings of the Survey Research Methods Section (Bradburn) | Respondent Burden | 1978 | http://www.asasrms.org/Proceedings/papers/1978_007.pdf |
| yan-2015 | U.S. Bureau of Labor Statistics (Yan, Fricker & Tsai) | Response Burden: What Predicts It and What is its Impact on Response Quality? | 2015-08-31 | https://www.bls.gov/cex/research_papers/pdf/yan-burden-report-asafellowship.pdf |
| chaudhary-2016 | Journal of Rural Social Sciences 31(3) (Kumar Chaudhary & Israel) | Influence of Importance Statements and Box Size on Response Rate and Response Quality of Open-Ended Questions in Web/Mail Mixed-Mode Surveys | 2016 | https://pdec.ifas.ufl.edu/satisfaction/articles/Kumar%20Chaudhary%20and%20Israel%20-%20Influence%20of%20Important%20Statements%20and%20Box%20Size.pdf |
| ruan-2017 | Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies 1(4) (Ruan et al.) | Comparing Speech and Keyboard Text Entry for Short Messages in Two Languages on Touchscreen Phones | 2017-12 | https://faculty.washington.edu/wobbrock/pubs/ubicomp-17.pdf |
| gavras-2022 | Journal of the Royal Statistical Society Series A 185 (Gavras et al.) | Innovating the collection of open-ended answers: The linguistic and content characteristics of written and oral answers to political attitude questions | 2022 | https://repositori.upf.edu/server/api/core/bitstreams/810c6a48-37a1-408d-899e-e1399d407da5/content |
| villar-2013 | Social Science Computer Review 31(6) (Villar, Callegaro & Yang) | Where Am I? A Meta-Analysis of Experiments on the Effects of Progress Indicators for Web Surveys | 2013 | https://openaccess.city.ac.uk/id/eprint/14427/4/Social%20Science%20Computer%20Review-2013-Villar-744-62.pdf |
| chopra-2023 | CEBI Working Paper 06/23, University of Copenhagen (Chopra & Haaland) | Conducting Qualitative Interviews with AI | 2023-09-15 | https://www.econ.ku.dk/cebi/publikationer/working-papers/CEBI_WP_06-23.pdf |
| guven-2026 | arXiv (preprint) | Can AI interview? Comparing AI-led to Human-led Chat Interviews | 2026-10-16 | https://arxiv.org/pdf/2610.23149 |
| xiao-2020 | ACM Transactions on Computer-Human Interaction (Xiao et al.), arXiv version 2 | Tell Me About Yourself: Using an AI-Powered Chatbot to Conduct Conversational Surveys with Open-ended Questions | 2020 | https://arxiv.org/pdf/1905.10700 |
| nosek-2012 | PLoS ONE 7(5) (Nosek et al.) | Presenting Survey Items One at a Time Compared to All at Once Decreases Missing Data without Sacrificing Validity in Research with Internet Volunteers | 2012-05-17 | https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0036771&type=printable |
| andreadis-2020 | Survey Research Methods 14(1) (Andreadis & Kartsounidou) | The Impact of Splitting a Long Online Questionnaire on Data Quality | 2020 | https://ojs.ub.uni-konstanz.de/srm/article/download/7294/6872 |
| koriat-1996 | Psychological Review 103(3) (Koriat & Goldsmith) | Monitoring and Control Processes in the Strategic Regulation of Memory Accuracy | 1996 | https://newiipdm.haifa.ac.il/wp-content/uploads/2015/05/Koriat-Goldsmith-1996-PsychRev.pdf |
| scoboria-2013 | Journal of Experimental Psychology: Applied 19(1) (Scoboria & Fisico), abstract only | Encouraging and clarifying "don't know" responses enhances interview quality | 2013 | https://doi.org/10.1037/a0032067 |
| jackle-2006 | ISER Working Paper 2006-32, University of Essex (Jäckle) | Dependent Interviewing: A Framework and Application to Current Research | 2006-06 | https://www.iser.essex.ac.uk/wp-content/uploads/files/working-papers/iser/2006-32.pdf |
