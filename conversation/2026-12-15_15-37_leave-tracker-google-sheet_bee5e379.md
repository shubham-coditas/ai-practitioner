# Leave tracker Google Sheet

- Date: 2026-12-15 15:37 India Standard Time
- Session: bee5e379-96a0-4a5d-9cbb-aa188d381844
- Folder: c:\Users\Coditas-Admin\Desktop\Projects\AI-Practioner
- Messages: 13

---

## User (15:37)

u r connected to google drive create an sheet there for leave traker

## Claude (15:37)

Using google-workspace to create the leave tracker sheet.

## Claude (15:37)

> _tool:_ `Skill` {"skill": "anthropic-skills:google-workspace"}

## User (15:37)

Base directory for this skill: C:\Users\Coditas-Admin\.claude\skills\synced\1757e0a0-6188-4002-b8ee-891c1cb843ec_3d04569f-b6e8-45cf-8aa3-0bf4b6f17d00\google-workspace

# Google Docs, Sheets, and Slides

The Google connectors are thin wrappers over Google's raw APIs, with almost no guidance of their own. This skill supplies that guidance: which connector does what, the rules that keep edits in the user's file, and, in one reference file per app, how each API really behaves. Most of the app-specific rules in the references were tested against Google's Docs, Sheets and Slides APIs; the rest were seen through the connectors, and a few have not been checked yet.

## Read the reference before you touch the file

| Working on | Read first | Why it matters |
|---|---|---|
| A Google Doc | `references/docs.md` | Docs edits address UTF-16 positions that shift after every insert and go stale after every write. Tabs and pending suggestions change the positions too. |
| A Google Sheet | `references/sheets.md` | Both write tools parse input like the Sheets UI, so text can silently become numbers or dates. Formatting needs numeric sheet IDs, 0-based ranges, and field masks without parentheses. |
| A Google Slides deck | `references/slides.md` | Positions are in EMU, an element's real size is its size times its scale, and an unmasked read can exceed 150 KB for three slides. Slides never shrinks text to fit. |

Read the reference for every app the task touches before the first edit. Embedding a Sheets chart in a deck means reading both. The references are short, and skipping one is how edits land in the wrong place.

## 1. Check the connectors before you start

| Connector | What it can do |
|---|---|
| Google Drive | Create files, upload and convert content, read a file as text, export (PDF and other formats), search, and rename or trash files it can change |
| Google Docs | Read a doc's full structure and edit it in place, directly or as suggestions |
| Google Sheets | Read values and structure, write values and formulas, format, add tabs and charts |
| Google Slides | Read a deck, add and edit slides, shapes, text, tables, and linked charts |

Drive can create all three file types. It can't edit a file after that. Without the matching editor connector, every change means a new file and a new link, and the user loses the link they already have.

1. Check which Google tools are available in this conversation. On surfaces where tools are deferred, search for and load the tools you need first, such as "google sheets update". Tool names differ by surface, so use the names your surface lists. If a search returns nothing, list all available tools before deciding the connector is missing, because the tool may exist under a different name.
2. If the editor tools are missing, tell the user. When you can list the conversation's connectors, say which case it is: a connector that is set up but turned off in this chat (ask them to turn it on in the chat's connector settings, then continue), or one that isn't connected at all (tell them which connector to add and what it enables).
3. With an editor connector missing, a request to create a new file continues with Drive. A change to an existing file stops and asks. See the missing-connector rule in section 2.
4. If the user asks only for a new file, create it with Drive. If the editor connector is off, add one line saying edits will need it.

Example: "I can create the sheet now. If you want changes later, turn on the Google Sheets connector in this chat first. Then I can edit this file, and the link will stay the same."

## 2. Rules for every file

- **A change goes in the same file.** "Change", "update", "fix", "add", and "switch it to" all mean the user wants the same file and link. Do not recreate the file to skip an edit.
- **A missing editor connector is a choice for the user, not a workaround for you.** When the user asks for a change to an existing file and the editor connector is missing, your whole reply is a short question, not a deliverable. Building the next-best thing feels helpful, but the user's file is still untouched and now there are two artifacts, which is the exact failure this skill exists to prevent. Lead with the fix: name the connector and say that with it on, the edit lands in their existing file and the link stays the same. You may offer an alternative, such as drafted text to paste or a file to import by hand, but only as a named option, and build it only after the user picks it. Example reply, in full: "To add the slide to your deck directly, turn on the Google Slides connector in this chat and I'll do it. Same deck, same link. Or I can draft the slide as a file you'd import by hand. Which do you prefer?"
- **Never trash a file the user didn't ask you to delete.** Drive can trash a file, but it can't restore one. The Docs, Sheets, and Slides connectors can't open a trashed file.
- **Read before you edit, and guard the write.** Send every Docs and Slides batch with `writeControl.requiredRevisionId` set to the `revisionId` from a read taken after your last write, including batches built on IDs or positions from your own earlier writes. The only exception is a batch made entirely of `replaceAllText` requests, even one limited to some tabs or slides. If the file changed since that read, whether from your own write or someone else's, Google rejects the whole batch instead of applying it at stale positions or IDs. Read again before each guarded batch, and don't reuse a revision ID from a write reply. On a rejection, read again and rebuild; never drop the guard. `read_doc` and `read_presentation` (the mask in `references/slides.md` includes it) return the ID. `read_slide_page` returns it only if its mask includes `revisionId`; `read_slide_page_thumbnail` and Drive `read_file_content` never do. For a saved read, the first line of `docs_index.py outline` or `slides_helper.py outline` shows it; if that line says `None`, read again with `read_doc` or `read_presentation`. `get_spreadsheet` doesn't return a `revisionId`, even when `fields` names it: send Sheets writes without `writeControl`, and read again right before a write that depends on positions.
- **Put everything for one step in one batch.** Batch requests run in order and atomically: if one is invalid, none apply. One call per logical step is faster and leaves no half-finished state.
- **Sheets field masks.** Write each path in full, with no parentheses: one path per item in `get_spreadsheet`'s `fields` list (`["spreadsheetId", "sheets.properties"]`), and comma-separated in a batch update request's `fields` string (`"userEnteredFormat.numberFormat,userEnteredFormat.textFormat.bold"`).
- **Verify the result.** Read the file again after each edit and check the result before you report it. A tool accepting the call does not mean the content is correct. Each reference has a Verify section.
- **Rename with Drive `update_file`.** A rename keeps the same link, but Drive may refuse it, as the next points say.
- **Drive can read the user's files, but it may refuse any change to a file that wasn't made through the Drive connector, even one the user owns.** That includes renaming, changing its description or other details, moving, trashing and sharing.
- **Check before you change a file with Drive.** Use the capability for that change: `canMoveItemWithinDrive` for a move with `update_file`, `canTrash` for `trash_file`, and `canEdit` for any other change with `update_file`. If the results you have don't show that capability, call `get_file_metadata` for that file first. Skip each file where the value is false, because Drive will refuse the change, and do the rest. These capabilities are only about the Drive connector's tools. They don't limit the Docs, Sheets or Slides connectors' own tools. `share_file` has no capability to check, so try it.
- **If Drive refuses a file anyway, don't retry it, request access, or make a copy.** Carry on with the other files. At the end, tell the user which files you skipped or Drive refused, with a link to each, that the Drive connector can usually only change files it made, whatever access they have, and that they can make those changes in Drive if their own access allows it.
- **Link every file you name.** When you name a Google file you created, copied, found, or edited, make its title a link, inside the sentence that says what you did: "I added the row to [Team roster](its link)." Don't set the file apart after a colon or on a line of its own ("I've created a file for you: Team roster"). If a Drive result says the user can already see or open a file from the chat, leave that file's link out unless they ask. Always give the link when the user asks for it, wants to send it to someone, or says they can't see or open the file, even if a result said they could. Don't tell the user to use a card or preview unless a result said one is shown. After an edit, say that the link stays the same.

## 3. Drive, for all three apps

- **Find a file:** use Drive search when the user names a file without a link. Confirm the match with the user if more than one file fits. A page can be short even when more files match (5 files at page size 20) and can repeat the previous page's last file, so follow the next-page token until none comes back, and drop repeated ids.
- **Create:** `create_file` with `contentMimeType` set to `application/vnd.google-apps.document`, `.spreadsheet`, or `.presentation` creates an empty file. Uploading content with a source type (HTML, CSV, .xlsx, .pptx) converts it into the matching Google type. Each reference says which route fits that app.
- **Read as text:** `read_file_content` returns a compact text rendering: Markdown for a Doc. It is a few KB where the editor connector's full read can be over 100 KB, so use it to understand content, then use the editor read when you need positions. For a Doc, pass `includeComments: true`; without it, emoji come out garbled and the end of the text is cut off. For a Sheet, read the data with `get_values`: Drive returns only a sample (the first rows, long values cut).
- **Export:** `download_file_content` with `exportMimeType: "application/pdf"` returns the rendered file as base64. It is large (about 65 KB of text for a four-slide deck), so export only for a visual check, and only where you can run code.

## 4. Helper scripts

The `scripts/` folder next to this file holds tested helpers. They turn the APIs' raw JSON into short readable summaries, and turn simple specs into correct request batches, so the error-prone arithmetic never happens by hand. Use them wherever you can run Python. Run them by their full path inside this skill's folder; the references write that folder as `<skill>`.

| Script | Commands | Used for |
|---|---|---|
| `docs_index.py` | `outline`, `find`, `new-table`, `fill-table` | Docs positions, text search with bold and suggestion state, adding a filled table in one call, filling an existing table |
| `sheets_helper.py` | `range`, `format`, `cells` | A1 ranges to grid ranges, formatting batches from a short spec, reading formulas and error cells |
| `slides_helper.py` | `outline`, `build` | Real slide geometry with overflow and overlap warnings, building slides from an inch-based spec |
| `render_export.py` | one command | Decoding a PDF export into page images to look at |

**Getting JSON to a script.** Large tool results are often saved to a file by the app, and the result tells you the path. Point the script at that path; the scripts read the file as the app saved it. When a result comes back in context and is small (a few KB, such as a masked read or sheet metadata), write it to a file and run the script on it. Don't re-type a large result into a file: that doubles the cost and invites copying errors. If a large result was cut off and not saved, read a smaller slice instead (a field mask, a range, or one tab) rather than guessing.

Every script prints `--help` with its full usage. Each reference shows the commands in context.

## 5. Common failures across apps

| Symptom | Cause | Fix |
|---|---|---|
| "No such tool available" | The tool is deferred, or the name is different on this surface | Search for and load the tool. Use the exact name your surface lists. |
| Permission denied on a file you created | The file is in the trash | Ask the user to restore it from Drive's trash. You can't restore it with the connectors. |
| 403, permission denied or "OAuth scopes do not allow" from Drive `update_file`, `trash_file` or `share_file` on a file that isn't in the trash | Drive may be limiting changes to files made through the Drive connector, even ones the user owns | Don't retry, request access, or make a copy. Carry on with the other files. At the end, link each refused file, say the Drive connector can usually only change files it made, and tell the user they can make the change in Drive if their own access allows it. |
| 400: required revision ID does not match | The file changed after your read: your own previous write, or someone else editing | Read again, rebuild the requests from the new read, and send them with the new revision. For Sheets, send them without `writeControl`. |
| A whole batch failed on one bad request | Batches are atomic | Fix the named request and resend the full batch. Nothing from the failed call was applied. |
| A read is too large or cut off | Unmasked editor reads include everything | Use Drive `read_file_content` (not for a Sheet), a field mask, a range, or a single tab. Run the helper on a saved result. |
| Two files where the user expected one | An edit was done by creating a new file | Make changes in place with the editor connector. Tell the user about the extra file; don't trash it without asking. |

Each reference ends with the failures specific to that app.

## 6. What the connectors can't do

When a request runs into one of these, say so plainly and do the alternative. *Reported*: seen through the connectors or in their tool schemas. *Untested*: not yet checked.

- **Claude can't see the user's screen.** No connector shows what the user has selected, or which file, tab or slide they have open. If "this" or "here" isn't clear from the chat, ask which file, heading, slide number or cell range they mean. *Reported.*
- **Comments:** `read_doc` with `commentsIncluded: true` has returned each comment with its place in the text. If the result shows `COMMENTS_VIEW_MODE_OMITTED` instead, use Drive `read_file_content` with `includeComments: true`, or ask the user to paste them. `update_doc` has accepted `insertComment` in one report, although its description is cut before listing it; if that request fails, say you can't add comments and offer to list your notes in the reply. *Reported.*
- **Suggestion mode can be refused** with "Unsupported WriteControl mode". Never make direct edits in its place: offer to list the proposed changes or to edit directly (see `references/docs.md`). *Reported.*
- **Request lists are cut short.** The `update_doc`, `update_spreadsheet` and `update_presentation` descriptions stop partway through their request lists. Requests missing from the description, such as `addDocumentTab` and `addChart`, have still worked, so try one before deciding it isn't supported. *Reported.*
- **Uploads travel inside the call.** `create_file` takes the whole file as text or base64, so an .xlsx or .pptx upload is slow and often fails. Build in the file with the editor connectors where you can, and keep uploads small. *Reported.*
- **Images need a public URL.** Slides `createImage` and Docs `insertInlineImage` fetch the image from a URL Google can reach; a file from the chat can't be inserted this way. For a deck, offer the .pptx route; otherwise ask the user to insert the image. *Untested.*
- **A Slides chart must already exist in a Sheet.** Create it there with `addChart`, then embed it with `createSheetsChart`. *Reported.*
- **Drive search uses `title`, not `name`.** `name contains '…'` fails with "Unsupported query field: name"; write `title contains '…'`, and put the file type in a `mimeType` clause. *Reported.*
- **Slides edits may not show in an open deck right away.** If the user doesn't see a change, ask them to reload the deck before you change anything again. *Reported; may be fixed.*

## Claude (15:37)

> _tool:_ `ToolSearch` {"query": "select:mcp__claude_ai_Google_Drive__create_file"}

## Claude (15:37)

> _tool:_ `mcp__claude_ai_Google_Drive__create_file` {"title": "Leave Tracker", "contentMimeType": "text/csv", "textContent": "Employee Name,Leave Type,Start Date,End Date,Working Days,Status,Reason,Approved By\nSample Employee,Casual Leave,2026-12-22,2

## Claude (15:38)

I created [Leave Tracker](https://docs.google.com/spreadsheets/d/1eB1QCXN4GhISIdq-Tojxh8DCFEJx-3BBwZ743NaatdY/edit?usp=drivesdk&ouid=103087742967453085551) in your Drive. I haven't opened it or read it back, so I haven't confirmed that the formulas and dates converted correctly.

- **Columns:** Employee Name, Leave Type, Start Date, End Date, Working Days, Status, Reason and Approved By.
- **Working Days:** this is a formula that counts weekdays between the start and end dates. It stays blank until both dates are filled in. It doesn't skip public holidays.
- **Rows:** there is one sample row, plus 9 empty rows with the formula already in place.

I only used the Drive connector, because the Google Sheets connector isn't authorized in this session. That means I couldn't add formatting, dropdowns or a leave-balance summary tab. If you authorize Google Sheets in your claude.ai connector settings, I can add those to this same file and the link will stay the same.

## User (15:41)

that was connected to kale account.
now its my shubha,.ghormade account

create an sheet there

## Claude (15:41)

Nothing was sent: this session can't continue on your current sign-in. To continue it here, sign in again with the account or API key it began with. To keep your current sign-in, start a new session, or run /fork to continue in a copy. The copy sends this session's earlier messages with your current sign-in.

## User (15:46)

r u logged in?

## Claude (15:46)

Nothing was sent: this session can't continue on your current sign-in. To continue it here, sign in again with the account or API key it began with. To keep your current sign-in, start a new session, or run /fork to continue in a copy. The copy sends this session's earlier messages with your current sign-in.

## User (16:25)

<pasted_content id="0840">
I'll take this as Spec-Driven Development, since that's the one you "implement" in a project. The core idea: **write the spec first, keep it in the repo, and let code (yours or an AI agent's) be built from it.**

## The basic workflow (same for new and existing projects)

1. **Specify.** Describe what to build and why: user stories, requirements, acceptance criteria, edge cases. Leave out how to build it.
2. **Plan.** Turn the spec into a technical plan: architecture, data models, APIs, libraries, constraints.
3. **Tasks.** Break the plan into small tasks you can review one at a time.
4. **Implement.** Build each task, by hand or with an AI agent, checking against the spec.
5. **Verify.** Write tests from the acceptance criteria. A feature is done only when it meets the spec.
6. **Keep the spec current.** When behaviour changes, update the spec first, then the code.

A typical layout:
```
/specs
  constitution.md        ← project-wide rules (stack, coding standards, testing, security)
  001-feature-name/
    spec.md              ← what & why
    plan.md              ← how
    tasks.md             ← checklist
```

## In a new project
- Start with a **constitution file**: the non-negotiables for this project, such as the tech stack, folder structure, error-handling style, test coverage expectations and API conventions.
- Write the spec for the first feature before any code.
- Set up tooling. GitHub's **Spec Kit** (`specify` CLI) builds this exact flow on top of Claude Code, Copilot and others. **Kiro** has it built in. You can also do it with plain markdown files plus a `CLAUDE.md` or `AGENTS.md` that tells the agent to read `/specs` first.
- Require every PR to link to its spec or task.

## In an existing project (adopt it gradually)
- **Don't spec the whole system up front.** Begin with the next new feature or a major change.
- **Reverse-engineer only what you touch.** Before changing a module, write a short spec of its current behaviour. An AI can draft this from the code, and you review it. That spec also becomes your regression safety net.
- Add a constitution that records the conventions you already follow, so new code matches the old.
- Add spec review as a step before code review. It catches design problems while they're still cheap to fix.
- Expand coverage as the code changes, instead of documenting everything at once.

## For a backend or EDI pipeline like yours
SDD works especially well where the rules are strict. Good candidates:
- EDI transaction mappings: segment rules, validation and error codes
- case-processing state transitions
- API contracts

Write these as specs with example inputs and outputs, then generate tests straight from those examples.

**Common pitfall:** specs that are vague, or that go stale. A spec isn't useful unless it's precise enough to test against and gets updated in the same PR that changes the behaviour.

I can draft a constitution file and a spec template for one of your projects, if you tell me its stack.
</pasted_content id="0840">

is the project created based on SDD?

## Claude (16:25)

Nothing was sent: this session can't continue on your current sign-in. To continue it here, sign in again with the account or API key it began with. To keep your current sign-in, start a new session, or run /fork to continue in a copy. The copy sends this session's earlier messages with your current sign-in.
