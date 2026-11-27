# Data format

UTF-8 CSV files in your data folder. Dates are `YYYY-MM-DD`; a time after the date is ignored.

## posts.csv

| Column | Type | Required | Meaning | Also recognised |
|---|---|---|---|---|
| `date` | date | yes | publish date | Published Date, Post Date, Publish Time, Created Date |
| `platform` | text | yes | linkedin, youtube, x and so on | Network, Channel |
| `title` | text | no | post title | Post Title, Caption, Video Title, Text |
| `format` | text | no | text, video, carousel and so on | Post Type, Type, Content Type |
| `impressions` | number | no | times shown | Views, Reach |
| `likes` | number | no | likes or reactions | Reactions |
| `comments` | number | no | comments or replies | Replies |
| `shares` | number | no | shares or reposts | Reposts, Retweets |

Column names ignore case, spaces and punctuation. Extra columns are kept when you add or update rows.

## Importing

```bash
socialwarden import export.csv --date-format %d/%m/%Y --map date="My column"
```

Import refuses to overwrite existing rows unless you pass `--append` or `--replace`. A replaced file keeps only the columns above.
