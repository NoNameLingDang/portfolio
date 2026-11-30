# What each folder is for

## Where to put new images

Put every new image in `image-originals/`, in the folder of the project it belongs to.
Nothing in there is ever rebuilt or overwritten.

| Folder | Page |
|---|---|
| `image-originals/home/` | Homepage (the project covers) |
| `image-originals/lark-project/` | Lark Project · LTC Scenario |
| `image-originals/lark-tasks/` | Lark Tasks · AI Intelligent Summary |
| `image-originals/lark-people/` | Lark People · HRMS |
| `image-originals/yida-data/` | Yida · Data Reports & Data Preparation |
| `image-originals/_not-used-on-site/` | Images no page uses. Kept in case you want them back. |

Do not put images in `portfolio-site/` or `dist/`. Both are rebuilt on every export, so anything added there is lost.

## The other folders

| Folder | What it is | Edit by hand? |
|---|---|---|
| `src/` | The pages and styles (the source of the site) | Yes |
| `public/` | The images and fonts the pages load, already compressed | Only through Claude |
| `image-originals/` | Your original, full-quality images | Yes, add images here |
| `portfolio-site/` | The exported site that gets zipped and published | No, rebuilt each time |
| `dist/` | Temporary build output | No, rebuilt each time |
| `scripts/` | The export script | No |
| `node_modules/` | Installed libraries | No |

## Which folder in `public/` belongs to which page

| Folder in `public/` | Page |
|---|---|
| `cover-1.png`, `cover-2.png`, `cover-3.png` | Homepage project cards |
| `Aboutme/` | About section |
| `ltc-case/` | Lark Project · LTC Scenario (also holds the site fonts) |
| `project2/`, `tasks/` | Lark Tasks · AI Intelligent Summary |
| `people-case/` | Lark People · HRMS |
| `yida-case/`, `cover-4.png` | Yida · Data Reports & Data Preparation |
| `ltc-assets/`, `project1/` | The older LTC page (`lark-project-ltc`), not linked from the homepage |
