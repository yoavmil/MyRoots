# Our family archive

Start with [OURFAMILY.md](OURFAMILY.md), family.json or a name under people/. Each record has its own file. Sources connect the stories to evidence. The research folder tracks work in progress. See schema/FORMAT.md and AGENTS.md. A missing folder means there are no records there yet.

Bringing over earlier work or following a new lead? The [research guide](guides/research.md) pairs local methods with specialist resources for interviews, historical place names, passenger lists, handwriting and more.

This folder may contain sensitive information. Every collaborator with read access to a Git repository can see its tracked files and history. A website password cannot protect a public repository. Always use a new, reviewed edition for a wider audience.

With Node 24 and a local checkout of [OurFamily.md](https://github.com/idogoldd/ourfamily.md), run the following from the software directory, replacing ../our-family with the path to this folder.

```sh
npm run validate -- ../our-family
npm start -- ../our-family
```

Keep originals backed up separately. If this folder came from a relative, ask before widening access. Changed files can be proposed on a branch and reviewed in a pull request.
