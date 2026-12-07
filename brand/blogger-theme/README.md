# Chipzo blog theme

The live theme is a re-skin layered on the theme the blog started with.

- `reskin/` - our own CSS, markup and script, plus `build-reskin.js`.
- `chipzo-theme.xml` - an earlier standalone theme. Do not apply it: swapping
  templates made the post list disappear.

Not in git (see `.gitignore`), because they include the third-party theme:

- `backup-original-theme-2026-12-03.xml` - the input to the build, required.
- `chipzo-reskin.xml` - the build output that is pasted into Blogger.
- `backup-live-theme-before-portal-2026-12-06.xml` - rollback copy.

Keep a private copy of those files. Blogger -> Theme -> Edit HTML always holds
the current live version.

Rebuild after editing `reskin/`:

```powershell
node reskin/build-reskin.js
```
