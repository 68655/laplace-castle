# 💡 Lessons learned

| What went wrong | What to do |
|---|---|
| Jobs piled up and nothing drained them | Queue them, run one at a time and keep a way to stop |
| A model answered the session instead of filing it | Say clearly that filing is its only job, and wrap the session in tags |
| Replies were cut off mid-JSON | Give enough output room and reject incomplete replies |
| A model guessed at a vague error | Require evidence, and accept "unknown" as an answer |
| One failure moved routing away from the best provider | Pass only that job on; move the rotation for limits |
| Weak models returned broken pages | Test each model on the same sample sessions first |
| Skill labels were invented | List the exact allowed words in `LLM.md` |
| Links broke in archived copies | Check every link after moving files |
| It looked done but had never run for real | Mark what is tested and what is not |
