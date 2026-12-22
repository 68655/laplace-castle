# 🩺 Troubleshooting

| You see | Likely reason | Try |
|---|---|---|
| `0 session(s) ready` | The file changed less than 15 minutes ago, or is not `.md` | Wait and run again |
| The session stays in `inbox/` | No provider could take it | Read the messages above; check keys |
| `HTTP 401` or `403` | Wrong or missing key | Make a new key and check the `.env` line name |
| `HTTP 404` or `410` | The model was renamed or retired | Update it in `scripts/providers.py` |
| `HTTP 429` | Rate limit | Wait; add another provider |
| `invalid reply` | The model did not follow `LLM.md` | Use another model |
| A ticket after three failures | The session could not be filed | Read the ticket; the file is still in `inbox/` |
| Cloudflare is skipped | No account ID | Add `CLOUDFLARE_ACCOUNT_ID` |

To retry a session that failed three times, edit and save the file.
