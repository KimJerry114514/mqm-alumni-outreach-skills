# MQM Alumni Coffee Chat Skills

Six core agent skills help Duke Fuqua **MQM** students turn an alumni directory into coffee chats.

1. **Find** the right people.
2. **Reach out** with a personal email or LinkedIn message.
3. **Prepare** for the first chat.
4. **Follow up** with a thank-you note.

Steve Dalton's *The 2-Hour Job Search* (second edition) inspired two optional strategies in this project. Use [LAMP](skills/lamp-prioritize/SKILL.md) to choose target employers and [3B7](skills/3b7-follow-up/SKILL.md) to follow up on invitations. [Book website](https://2hourjobsearch.com/)

You confirm who to contact, review the drafts, and approve every send.

The skills use the `SKILL.md` format and can be installed in **Claude Code** or **Codex**. See [Install](#install) for Claude web and desktop uploads.

> 中文快速上手见 [下方](#中文快速上手)。

> [!WARNING]
> **LinkedIn can restrict your account if it sees high-frequency profile visits.**
> When an agent opens many LinkedIn profiles in a short time, LinkedIn may flag it as automated access and temporarily restrict your account. Repeated restrictions can last longer. This has already happened while building these skills. To avoid it:
> - Only look up people on your **shortlist**, never the whole directory.
> - Work in **small batches** with breaks in between. Don't run several agent sessions on LinkedIn at the same time.
> - If LinkedIn shows a CAPTCHA, a warning or a restriction page, **stop right away** and wait. Don't retry or try to get around it.
> - For your own profile and the profile of someone you're meeting, use **More → Save to PDF** instead of having the agent browse it.
> - No visit rate is guaranteed safe. You use LinkedIn under your own account and its terms.
>
> **LinkedIn 高频访问可能导致账号被限制（封号）。** agent 短时间内打开大量主页，会被 LinkedIn 判定为自动化访问，账号会被临时限制，多次触发可能限制更久；开发这套 skill 时就遇到过。请只查名单上的人、分小批进行；看到验证码、警告或限制页面就立刻停下，不要重试或想办法绕过。

---

## Why this exists

The Career Management Center (CMC) shares an Excel directory of MQM alumni in the US. It already has each alum's **LinkedIn link** and basic information (name, nickname, current employer and title, location, MQM track, class year), but **no email addresses**. Emails can be looked up through **Canvas** (the Fuqua alumni directory).

Turning that list into good conversations takes many hours by hand. You have to:
- choose who to contact;
- find their emails;
- write a thoughtful message to each person;
- prepare questions before each chat;
- write a thank-you note afterward.

These skills do the tedious parts. The writing patterns come from real outreach emails, prep notes and thank-you notes that got a high reply rate from MQM alumni. Everything is anonymized: every fact about you comes from **your** resume and notes, never from the original author.

### Getting the alumni directory

The directory is only available to MQM students, through Canvas (Duke login required):

1. Open the Canvas course [**MQM 2027 Careers**](https://fuqua.instructure.com/courses/4011). Other classes should use their own MQM Careers course.
2. Go to [**Pages**](https://fuqua.instructure.com/courses/4011/pages).
3. Open **Target: Research Resources - Networking With MQM Alumni**.
4. Click **"Click here for the MQM Alumni US LinkedIn directory"**. This is the section you're looking for:

   ![The "Networking With MQM Alumni" section on the Canvas Pages page, with links to the MQM Alumni US LinkedIn directory and the MQM Alumni Asia directory](docs/images/canvas-networking-with-mqm-alumni.png)

5. Download it (**File → Download → Microsoft Excel (.xlsx)**) and save it on your computer. Give the agent that local path.

The same section also links an **MQM Alumni Asia directory**, which includes alumni who offered ways to be contacted. The skills work with it too, as long as you download it as `.xlsx` or `.csv`.

Please don't repost the directory link or file outside MQM channels, and never commit it to GitHub.

> [!IMPORTANT]
> **Proceed with respect.** CMC notes that some alumni have reported students ghosting scheduled calls or reaching out unprofessionally. Every message you send also reflects on the MQM community, so:
> - Keep your list focused. Contact people you genuinely want to learn from, not everyone at once.
> - Reply to alumni promptly, and confirm time zones when scheduling.
> - Show up on time. If you have to cancel, tell them as early as you can and apologize.
> - Prepare before the chat (`prepare-coffee-chat`), keep to the time you asked for, and send a thank-you note within 24 hours (`write-thank-you-note`).
> - Review every draft before it goes out. The skills never send anything without your approval.

---

## The skills at a glance

| Stage | Skill | Use it when | You give it | You get |
| --- | --- | --- | --- | --- |
| **Before finding alumni** · optional | [`lamp-prioritize`](skills/lamp-prioritize/SKILL.md) | You want to choose which companies to approach | Employers, roles or locations, and your preferences or chat notes | A ranked employer list and the first batch to approach |
| **1. Find** | [`match-alumni`](skills/match-alumni/SKILL.md) | You don't know who to contact yet | Directory path and sheet; your resume, LinkedIn PDF and preferences | A new **shortlist sheet**, with a fit level and a reason for each person |
| **1. Find** | [`collect-alumni-emails`](skills/collect-alumni-emails/SKILL.md) | Many people on your list have no email | The sheet to fill | The Email column filled in or labeled |
| **2. Reach out** | [`draft-alumni-outreach`](skills/draft-alumni-outreach/SKILL.md) | You're ready to write invitations | Your resume, optional goal | An email and a LinkedIn message for each person, in the sheet |
| **2. Reach out** | [`send-alumni-outreach`](skills/send-alumni-outreach/SKILL.md) | You've approved the drafts | Your Duke Outlook, signature yes/no, a test address | Emails sent and `Sent Email` marked |
| **After sending an invitation** · optional | [`3b7-follow-up`](skills/3b7-follow-up/SKILL.md) | You're waiting for replies or need to update reminders | Actual send dates, replies, and any follow-ups already sent | A dated action list, with Outlook Calendar reminders or an importable `.ics` file on request |
| **3. Prepare** | [`prepare-coffee-chat`](skills/prepare-coffee-chat/SKILL.md) | Someone agreed to a **first** coffee chat | Their LinkedIn PDF, the 2–3 things you most want to learn | `Coffee Chat with <Name>.docx` prep doc |
| **4. Follow up** | [`write-thank-you-note`](skills/write-thank-you-note/SKILL.md) | The chat just ended | Your notes from the chat | A thank-you note: email, LinkedIn or WeChat |

### Core coffee chat workflow

![Core workflow: find alumni, reach out, prepare for the first chat, and write a thank-you note.](docs/images/workflow.png)

Every skill also works on its own. For example, you can use `prepare-coffee-chat` for someone you met at a career fair.

### Optional employer ranking and outreach tracking

- **Start with LAMP when you're choosing companies.** Ask `lamp-prioritize` to rank your list by Motivation, then Posting, then Advocacy. The default first batch is five employers. Give that list to `match-alumni` as a company preference, or revisit the ranking after a coffee chat adds information about a role or team.
- **Start 3B7 once an invitation has actually gone out.** Ask `3b7-follow-up` to use your sent mail, confirmed send log, or recorded LinkedIn send date alongside the latest replies. Both checks count from the first send. At three business days, consider another person at the same company. At seven business days, review whether to follow up once with the original contact. If they agree to chat, close their cold-outreach reminders and move to scheduling.
- **Use the chat's actual end time for the thank-you deadline.** A confirmed meeting invitation gives the scheduled time. Use your confirmation or dated call notes for the actual end time. Sent mail confirms when the thank-you went out.
- **Use a monthly review to stay in touch.** The optional Harvest Cycle step records agreed follow-ups and checks for meaningful updates for the contacts you choose. A specific date or trigger takes priority.
- **Use Outlook Calendar for due dates.** Outlook is the default. You can specify a different calendar when asking the skill to set reminders. With write access, it sets personal reminders without guests, using `Free` availability where supported. When direct calendar access is unavailable, it can export an `.ics` file for Outlook. Keep actual sends and replies in your outreach log. After a chat, use `write-thank-you-note` for the thank-you draft. [Microsoft's Outlook import instructions](https://support.microsoft.com/en-us/outlook/import-or-subscribe-to-a-calendar-in-outlook-com-or-outlook-on-the-web)

For the scoring and timing rules, see the [book's public companion guide](https://tantor-site-assets.s3.amazonaws.com/bonus-content/N5086_2HourJob/N5086_2HourJob_BonusPDF.pdf).

---

## Install

The Claude Code plugin and terminal installer include all eight skills. To install individual skills, copy their folders or upload their ZIPs.

### Claude Code plugin

Inside Claude Code, type:

```
/plugin install mqm-coffee-chat --marketplace KimJerry114514/mqm-alumni-outreach-skills
```

With Claude Code versions before 2.1.275, use two commands:

```
/plugin marketplace add KimJerry114514/mqm-alumni-outreach-skills
/plugin install mqm-coffee-chat@mqm-coffee-chat
```

To get updates later, open `/plugin`, go to **Marketplaces**, select **mqm-coffee-chat**, and choose **Update marketplace**.

### Codex, or Claude Code without plugins: one line in Terminal

```bash
curl -fsSL https://raw.githubusercontent.com/KimJerry114514/mqm-alumni-outreach-skills/main/install.sh | bash
```

It downloads the latest skills and copies them into `~/.claude/skills/` and/or `~/.codex/skills/`, whichever exists. Run the same line again to update.

To pick a target, add an option. Codex only:

```bash
curl -fsSL https://raw.githubusercontent.com/KimJerry114514/mqm-alumni-outreach-skills/main/install.sh | bash -s -- --codex
```

Any other agent's skills folder:

```bash
curl -fsSL https://raw.githubusercontent.com/KimJerry114514/mqm-alumni-outreach-skills/main/install.sh | bash -s -- --dir /path/to/skills
```

### Claude web or desktop

Open **Customize → Skills → + → Create skill → Upload a skill** and upload one ZIP per skill. [Claude upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Download available ZIPs from [GitHub Releases](https://github.com/KimJerry114514/mqm-alumni-outreach-skills/releases/latest). If your release predates LAMP and 3B7, build their ZIPs from a checkout that includes the two skill folders. Run these commands from the repository root.

```bash
git archive --format=zip --output=lamp-prioritize.zip HEAD:skills lamp-prioritize
git archive --format=zip --output=3b7-follow-up.zip HEAD:skills 3b7-follow-up
```

### ChatGPT

In a workspace with Skills enabled, open **Plugins → Skills → Add → Upload from your computer**. Use individual ZIPs from [GitHub Releases](https://github.com/KimJerry114514/mqm-alumni-outreach-skills/releases/latest) or build them using the method above. [ChatGPT upload instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

The prep and thank-you skills work well this way. The skills that read Excel files or drive your browser work best in Claude Code or Codex.

### Manual install

```bash
git clone https://github.com/KimJerry114514/mqm-alumni-outreach-skills.git
cp -R mqm-alumni-outreach-skills/skills/* ~/.claude/skills/
```

For Codex, use `~/.codex/skills/` instead.

After installing, **restart your agent**. You can call a skill by name ("use prepare-coffee-chat") or just describe what you want; the agent picks the right one.

### What you'll need for the core MQM workflow

- Your own downloaded copy of the CMC directory (`.xlsx`) or a CSV export of it.
- Your resume (PDF, DOCX or text). Recommended: your LinkedIn profile as a PDF (your profile → **More → Save to PDF**).
- For finding emails: the browser your agent controls, **logged in beforehand** to LinkedIn and the Fuqua alumni directory (see step 2 below).
- For sending: your Duke Outlook. With your saved signature you need Outlook on the web open in your browser; without it, a mail connector (MCP) for your Outlook account.
- For prep docs: Word, or any app that opens `.docx`. Markdown is used if Word output isn't available.

---

## How to use each skill

### 1. `match-alumni`: choose who to contact

**Say:** *"I want to reach out to MQM alumni for coffee chats. Use match-alumni."*

The agent asks, one step at a time:

1. The local path to your directory file, and which sheet.
2. Whether you've already filtered the sheet.
   - **Yes**: your visible rows are used as-is. It only points out duplicates and people with no way to reach them.
   - **No, pick for me**: it continues with steps 3 and 4.
3. Your resume, and optionally your LinkedIn PDF.
4. Your preferences, in your own words: regions, industries or companies, kinds of roles, class years, and how many people. Skip anything you're unsure about; it will suggest directions from your resume.

**You get** a new sheet in your workbook, named like `Shortlist Alex 1110`. For a CSV, it's a new `-shortlist` CSV. Your original sheet is never changed.

| Column | Meaning |
| --- | --- |
| Original person columns | Name, nickname, email, LinkedIn, employer, title, location, track, class |
| `Source Sheet`, `Source Row` | Where the person came from, so two alumni with the same name never get mixed up |
| `Fit` | Strong or medium |
| `Match Reason` | One sentence you can check, e.g. *"Moved from audit analytics at a Big 4 firm to data analytics in tech; your accounting data analytics degree connects directly."* |
| `Keep?` | Put `N` to drop someone |
| `Email Content`, `LinkedIn Message` | Filled in by the drafting step |
| `Sent Email`, `Sent LinkedIn` | Your own send status, starting blank |

**Tips**
- It suggests about 50% more people than you asked for, so you can trim the list.
- It keeps at most two people per company unless you name the company.
- If too few people fit, it tells you which condition is the bottleneck and offers ways to relax it. It never loosens your criteria on its own.
- Contact marks already in the file (`Sent Email`, colors) are ignored. They may be someone else's.

### 2. `collect-alumni-emails`: fill in missing emails

**Say:** *"Find the missing emails for the people on my shortlist."*

> [!IMPORTANT]
> **Log in first.** Before running this skill, open the browser your agent controls (for example Chrome with the Claude extension, or your Codex browser) and log in to both:
> - **LinkedIn** (linkedin.com).
> - **FuquaWorld**, with your Duke login. Go to **People → Directory Search** ([go.fuqua.duke.edu/fw/directory/search](https://go.fuqua.duke.edu/fw/directory/search)), the page shown below. Alumni are found with the **Alumni** filter, or through the **Alumni Directory** link.
>
> Keep both tabs open. The agent checks that you're logged in before it starts, and pauses if a login page appears. It never types your password for you.

![FuquaWorld People → Directory Search page, with the search box, the Students and Alumni filters on the left, and the Alumni Directory link](docs/images/fuqua-directory-search.png)

- Checks LinkedIn contact info and the Fuqua alumni directory in your logged-in browser.
- Writes an email only when name, class year and employer all match.
- School (`@duke.edu`) and alumni-forwarding (`@alumni.duke.edu`) addresses are labeled instead of used, since they're often not read.
- It stops and saves progress on any LinkedIn warning or CAPTCHA.

Run it on your **shortlist**, not the whole directory (see the LinkedIn warning above).

### 3. `draft-alumni-outreach`: write the invitations

**Say:** *"Write the emails and LinkedIn messages for my shortlist."*

- Uses **only your facts**, from your resume and LinkedIn PDF. Participation is never written as leadership, and prototypes are never called production systems.
- Picks **one** experience of yours that genuinely connects to each alum, and asks one or two specific questions about their work.
- Uses `Match Reason` from your shortlist as the starting point.

| Email in the sheet | Email draft | LinkedIn message |
| --- | --- | --- |
| Verified personal email | Yes | Yes |
| School or alumni address | No | Yes |
| Missing | No | Yes, when the person's identity is clear |

The email shape that worked well (110–160 words):

```
Subject: Coffee Chat Request from <your school/program> Student

Hi <first name or nickname>,

I'm <your name>, a current <program> student at <school>, graduating in <month year>.
I came across your profile and was especially interested in <their specific work or career move>.

<One real, related experience of yours.> I'd love to hear <one or two questions about their role or team>.

Would you be open to a 20-minute virtual coffee chat via Zoom sometime in the next two weeks?
I'd be happy to work around your schedule. Thank you for considering it!

Best,
<your name>
```

Edit drafts directly in the sheet, or tell the agent what to change.

### 4. `send-alumni-outreach`: send from your Duke Outlook

**Say:** *"Send a test of the first email to me at <your email>."* Then: *"Looks good. Send the emails to everyone on the shortlist."*

Before sending, it asks once: **do you want your saved Outlook signature?**

| Your answer | How it sends | Trade-off |
| --- | --- | --- |
| Yes, with signature | Opens each email in Outlook on the web, inserts your saved signature and sends | Slower, but identical to sending by hand |
| No, or a plain-text sign-off | Sends through a mail connector logged in as your Outlook account | Much faster; no image signature |

- It checks the connector is logged in as **your** address before anything goes out.
- Test sends never mark anyone as sent. Each confirmed real send sets `Sent Email` = 1, and rows already marked are skipped, so a rerun never double-sends.
- **LinkedIn messages are never sent automatically.** Send them yourself, then tell the agent who you messaged so it fills in `Sent LinkedIn`.

### 5. `prepare-coffee-chat`: get ready for the first chat

**Say:** *"Help me prepare for my coffee chat with <name>. Here's their LinkedIn PDF. I'm most interested in <topic 1>, <topic 2> and <topic 3>."* Add any article, blog post, talk or personal website of theirs. These usually lead to the best questions.

It also asks the format (Zoom or in person), how long, the language, and whether someone introduced you.

**You get** a Word doc, `Coffee Chat with <Name>.docx`:

- **Why this person**: their unique value compared with other alumni, narrowed to two core questions. This part is for you only.
- **Company and team brief**: so you don't spend the chat asking what's on their website.
- **Conversation arc**: one line that ties the questions together, e.g. *Their Journey → Current Work → How AI Is Changing the Role → What That Means for You → Who Else to Meet*.
- **Warm-up**: a small-talk hook from their profile, such as a hobby, a shared school or a recent event.
- **One-minute elevator pitch, told as a story**: where you started, what you discovered about yourself, one concrete moment from an internship or project, and the role you want. Once you approve a version it is reused for every chat; only the last line, why you wanted to talk to *them*, changes.
- **5–7 question groups**, each with:
  - a main question grounded in something specific on their profile;
  - a follow-up;
  - a private "why ask" line;
  - a transition line to the next group.
  
  The Top 4 are starred. Sponsorship and referral questions sit under "If time allows", phrased softly.
- **Don't-ask list**, **closing script**, space for notes under each question, and an **after-chat checklist**.

**Tips**
- It's a first draft. Edit it by hand or tell the agent what to change; it revises the same doc and keeps what you've approved.
- With 20 minutes, plan on about four question groups.
- Chinese-speaking alumni can get the whole doc in Chinese.
- First chats only. By the second chat you'll know the person well enough to prepare yourself.

### 6. `write-thank-you-note`: follow up after the chat

**Say:** *"Write a thank-you note to <name> based on my notes."* If you used `prepare-coffee-chat`, the notes you took in that doc are used automatically.

It may also ask:
- the date and format of the chat, and roughly how long it was;
- any concrete help they offered, such as people to contact, forwarding your resume, or a mock interview;
- anything you've already done based on their advice;
- any follow-up questions;
- the channel: email (default), LinkedIn or WeChat.

**The structure that worked well** (150–250 words, sent the same day or the next):

1. Thanks, plus one detail unique to this chat: "nearly two hours", "meeting in person", or who introduced you.
2. One or two **specific takeaways** in your own words, and how you'll use them: *"One takeaway that especially stayed with me was your point that…"*
3. **Actions you've already taken**, such as reaching out to the people they recommended, and thanks for concrete help.
4. Optional: up to two clearly numbered follow-up questions.
5. Stay in touch, with a reason to come back: *"Once my resume and projects are in better shape, I'd love to send them your way."*

**Rules it follows**
- Every takeaway comes from your notes. Nothing is invented.
- No referral asks in the first thank-you note.
- No attachments unless they asked.

It only drafts. Use `send-alumni-outreach` or your own Outlook to send it.

---

## Your data and privacy

- **Never commit the CMC directory, CSV exports, resumes, prep docs, notes, send logs or personal calendar exports to GitHub.** They contain personal information about alumni and you. The repository ignores common local formats, including `.ics` exports.
- Personal profiles, run logs and backups are stored outside the skills, in `~/.alumni-outreach/` (override with `ALUMNI_OUTREACH_HOME`).
- Each student should work on **their own copy** of the directory, so shortlists, drafts and send status never mix.
- The skills never extract passwords, cookies or tokens from your browser or mail client.

---

## FAQ

**Can I use only the prep and thank-you skills?**
Yes. They don't need the directory. Give them the person's profile and your notes.

**Can I use a CSV instead of Excel?**
Yes. Encoding and delimiter are kept, and the shortlist becomes a separate CSV.

**I'm not a data science person. Will this still fit me?**
Yes. Your direction comes from your resume and the preferences you give, not from the original author's background.

**The agent says too few alumni match.**
Pick one of the relaxations it offers: a wider region, counting earlier roles, or broader role types.

**What if the Excel file is open?**
The agent asks you to close it first, or writes to a copy and tells you where it is.

---

## Known limits

- `collect-alumni-emails` was written around the Fuqua alumni directory. It stores its run logs under a Codex-style folder (`~/Library/Application Support/Codex/alumni-email-runs/` on macOS).
- For chat prep, give the agent a profile PDF and the questions you care about. Specific notes or a link to the person's work help it tailor the questions.
- The CMC directory may be out of date (it says so in its own header). Drafts describe earlier roles as "earlier experience" when unsure.
- A reply is never guaranteed. Keep your list focused and your messages genuine.

---

## 中文快速上手

六个核心 Skill 帮 MQM 同学完成 **找人 → 邀约 → 准备 → 聊后致谢**。

项目中的部分策略受 Steve Dalton 的《The 2-Hour Job Search》第二版启发，包括用 **LAMP** 排目标公司，以及在邀约发出后用 **3B7** 安排跟进。 [图书官网](https://2hourjobsearch.com/)

CMC 整理的校友 Excel 里已有学长学姐的 **LinkedIn 链接**和基本信息，但**没有邮箱**；邮箱可以通过 **Canvas**（Fuqua 校友目录）查到。

**获取校友表**（需 Duke 账号登录 Canvas）：
1. 打开 Canvas 课程 [MQM 2027 Careers](https://fuqua.instructure.com/courses/4011)（其他届用各自的 MQM Careers 课程）。
2. 进入 [Pages](https://fuqua.instructure.com/courses/4011/pages)。
3. 打开 **Target: Research Resources - Networking With MQM Alumni**。
4. 点击 **Click here for the MQM Alumni US LinkedIn directory**（位置见上方英文部分的截图）。
5. 选 File → Download → Microsoft Excel (.xlsx)，保存到本地，把路径告诉 agent。

同一段里还有一份 **MQM Alumni Asia directory**（亚洲校友表，含愿意被联系的校友及联系方式），下载成 `.xlsx` 或 `.csv` 后同样可以用。

请不要把表格链接或文件转发到 MQM 以外的地方。

> [!IMPORTANT]
> **请保持礼貌和专业。** CMC 提醒：有校友反映，学生约了通话却不出现，或者联系方式不专业。你发出的每一条消息也代表 MQM 的整体形象：
> - 只联系真正想请教的人，不要一次群发给所有人；
> - 及时回复校友，约时间时确认好时区；
> - 准时出席；需要取消时尽早告知并道歉；
> - 聊之前认真准备（`prepare-coffee-chat`），控制在约定时长内，24 小时内发感谢信（`write-thank-you-note`）；
> - 发送前逐封检查草稿，这些 skill 不会在你确认前发送任何内容。

**安装**（装好后重启 agent）：
- **Claude Code**：在 Claude Code 里输入 `/plugin install mqm-coffee-chat --marketplace KimJerry114514/mqm-alumni-outreach-skills`
- **Claude 网页或桌面端**：到 **Customize → Skills → + → Create skill → Upload a skill** 逐个上传 ZIP。LAMP 和 3B7 的打包命令见 [上方](#claude-web-or-desktop)
- **Codex 或其他 agent**：在终端粘贴 `curl -fsSL https://raw.githubusercontent.com/KimJerry114514/mqm-alumni-outreach-skills/main/install.sh | bash`
- **ChatGPT**：在已启用 Skills 的工作区，通过 **Plugins → Skills → Add → Upload from your computer** 逐个上传 ZIP。可从 [Releases](https://github.com/KimJerry114514/mqm-alumni-outreach-skills/releases/latest) 下载已有的包。

**怎么用：**

| 阶段 | Skill | 对 agent 说 | 得到 |
| --- | --- | --- | --- |
| 选公司 · 可选 | [`lamp-prioritize`](skills/lamp-prioritize/SKILL.md) | 「结合我的目标岗位和 coffee chat 笔记，帮我重排这份公司名单」 | 按 Motivation → Posting → Advocacy 排序，默认挑出首批 5 家 |
| 找人 | `match-alumni` | 「我想联系 MQM 校友约 coffee chat，先用 match-alumni」 | 依次回答：表格路径和 sheet → 是否已经筛好 → 简历和 LinkedIn PDF → 偏好（地区、行业、岗位、年份、人数）。得到一张新的名单 sheet，每人附匹配理由；在 `Keep?` 列填 N 剔除 |
| 找人 | `collect-alumni-emails` | 「帮名单上没邮箱的人找邮箱」 | **开始前先在 agent 用的浏览器里登录 LinkedIn 和 FuquaWorld（Duke 账号），打开 People → Directory Search 页面（见英文部分截图），两个页面保持打开**；agent 会先确认登录状态再开始。只查名单上的人，分小批进行 |
| 邀约 | `draft-alumni-outreach` | 「给名单写邮件和 LinkedIn 私信」 | 每人一封邮件和一条私信，只用你简历里的事实 |
| 邀约 | `send-alumni-outreach` | 「先发一封测试到我的邮箱」，确认后「全部发送」 | 先问要不要带 Outlook 签名：带签名就在 Outlook 网页逐封发（较慢）；不带就用连接器直接发（较快）。LinkedIn 私信自己手动发 |
| 邀约后 · 可选 | [`3b7-follow-up`](skills/3b7-follow-up/SKILL.md) | 「根据我实际发送的日期和最新回复，整理今天的 3B7，并设置提醒」 | 首发后第 3 个工作日查看是否联系同公司的下一位，第 7 个工作日查看是否跟进原联系人一次。默认用个人 Outlook Calendar，也可导出 `.ics` 导入 Outlook |
| 准备 | `prepare-coffee-chat` | 「帮我准备和某某的 coffee chat」，附对方 LinkedIn PDF 和你最想聊的 2–3 点 | Word 准备稿：为什么找这个人、公司背景、聊天主线、开场寒暄、1 分钟故事式自我介绍（认可过的版本每次沿用，只改最后一句）、标出 Top 4 的问题、不建议问的问题、收尾和会后清单。这是底稿，你改完它会在同一份上继续调整 |
| 聊后致谢 | `write-thank-you-note` | 「根据我的笔记给某某写感谢信」 | 当天或第二天发：感谢加一个具体细节 → 一两条具体收获 → 已经采取的行动 → 可选追问 → 约定之后同步进展。可选邮件、LinkedIn 或微信版本 |

3B7 从邀约实际发出算起。聊后致谢则从实际结束时间算，会议邀请提供排定时段，用户确认或通话记录可核实实际结束时间。感谢信的发送时间用于确认是否已经致谢。

感谢信之后，可对你指定的联系人做每月回顾，看看有没有值得同步的进展。双方约定了日期或触发条件时，按约定跟进。

**注意事项：**
- **不要把 CMC 的 Excel、简历、准备稿、笔记、发送记录或个人日历导出文件上传到 GitHub。**
- 每个人用自己的表格副本。
- **LinkedIn 高频访问会被限制甚至封号**：
  - 只查名单上的人，分小批、中间留间隔；
  - 不要同时开多个 agent 访问 LinkedIn；
  - 出现验证码、警告或限制页面立刻停止，不要重试；
  - 主页一律用 Save to PDF 导出，不让 agent 去浏览。

---

## License

[MIT](LICENSE)
