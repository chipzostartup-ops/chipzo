# CHIPZO premium theme

File to upload: `chipzo-premium-theme.xml` (same folder as this guide).

## What was wrong with the current design

- It does not use your logo. The header shows a typed "C chipzo" mark.
- Dark navy and neon green, none of your blue or orange.
- Reads as a tutorial blog: no job, internship or walk-in sections.
- Menu has study topics only. No About, Jobs or Internship links.
- Footer has no About, Disclaimer or Terms columns.
- Moving backgrounds, a typing effect and scroll fades add work on phones.
- Popular Posts and Categories widgets exist but are hidden.

## The redesign

White and pale blue pages, navy text, blue links, orange for actions and the
active menu item. Fira Sans, close to the lettering in your logo. A chip with
circuit traces is the one decorative element.

## What changed

- Sticky header with your hosted logo, eight menu items, search, mobile menu.
- Hero with your heading, two buttons and search.
- Ten category cards.
- Latest jobs, internship and walk-in sections filled from your labels.
- Post cards with job details; walk-ins marked "Upcoming" or "Date passed".
- Post page: breadcrumb, labels, job summary box, styled tables, lists, notes,
  Apply button, FAQ, share, author, related posts, comments.
- Sidebar: Search, Popular Posts, Recent posts, Categories, Follow.
- Four-column footer.
- Four empty ad slots: below header, sidebar, inside article, after article.
- BlogPosting and breadcrumb structured data. No JobPosting markup.
- Set the Categories widget to show all labels (it was limited to demo labels).
- Removed the dead Google+ button, which made the file invalid XML.

All 32 original widgets are still in the file.

## Install

Installed on the live blog on 7 December 2026. Rollback file:
`backup-live-theme-before-premium-2026-12-07.xml`.

1. Blogger > Theme > the arrow next to **Customise** > **Backup**. Keep that file.
2. Same menu > **Restore** > **Upload**, then choose `chipzo-premium-theme.xml`.
3. Open the blog in a private window and run the checklist below.
4. Settings > Meta tags: turn on search description and write one sentence.
5. Theme > arrow menu > **Mobile settings**: choose the desktop theme (responsive)
   if a mobile theme is selected.

Rollback: Restore the backup from step 1.

The file is built from the theme saved on 3 December 2026. If you changed any
widget in Blogger Layout after that, check it after uploading.

## How to publish a job

Add labels:

| Post type | Labels |
|---|---|
| Any job | `Jobs`, plus `VLSI Jobs` and a topic such as `DFT` or `STA` |
| Fresher or experienced | `Freshers` or `Experienced` |
| Internship | `Internship` |
| Walk-in drive | `Walk-in` (add `Jobs` to list it under Latest jobs) |

Then write the details in the post, one per line or as a two-column table. Cards
show only what you write:

```
Company: <name>
Location: <city>
Experience: <range>
Walk-in Date: 20 December 2026
Mode: Remote or On-site
Duration: <length>
```

Write dates as `20 December 2026` or `2026-12-20`. Formats like 12/01 are shown
as written but not marked upcoming or passed.

Link text "Apply Now" becomes an orange button. A heading containing "FAQ"
followed by sub-headings gets FAQ styling.

## Ads

Add a gadget to an "Ad: ..." section in Layout once AdSense approves the site.
Empty slots take no space. A good design does not guarantee approval.

Before applying:

- The widgets "Header Ads Widget" and "Ad space" hold code from a different ad
  network. This theme does not show them. Delete their contents in Layout.
- Disclaimer and Terms are pages on `chipzostartup.blogspot.com`. Create them on
  `chipzovlsi.blogspot.com` and update the two footer links.

## Testing checklist

- [ ] Home page: logo, menu, hero, categories, three job sections, post cards
- [ ] Sidebar is beside the content on a computer and below it on a phone
- [ ] Popular Posts and Categories show real entries
- [ ] Phone: menu opens and closes, no sideways scrolling
- [ ] Header search and hero search return results
- [ ] A label page, "Older posts" and an archive link open correctly
- [ ] A post: breadcrumb, header picture, tables, share buttons, related posts
- [ ] A comment can be written
- [ ] A static page (About, Privacy, Contact) reads well
- [ ] One test job post shows its details on the card and post page
- [ ] Run a post URL through Google's Rich Results Test
- [ ] Run PageSpeed Insights on mobile
