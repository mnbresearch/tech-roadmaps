# Frontend engineer · 6 months

[All roadmaps](../README.md) · You will be able to: build fast, accessible, well-tested web applications with React and TypeScript, and reason about how browsers render them.

---

## Month 1 · HTML, CSS and how the web works

**Learn**
- **Semantic HTML:** forms, landmarks, headings. See [MDN: Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development).
- **CSS:** the box model, flexbox, grid, responsive design, custom properties. See [web.dev: Learn CSS](https://web.dev/learn/css).
- **Browser developer tools:** Elements, Network and Performance panels.

**Build:** three responsive pages copied from real sites you like, with no frameworks. Check them at 375 px and at 1440 px.

**You are ready when** you can build any static layout without reaching for a CSS framework.

## Month 2 · JavaScript, properly

**Learn**
- **Fundamentals:** scope, closures, `this`, prototypes, modules. See [javascript.info](https://javascript.info/).
- **Async:** the event loop, promises, `async`/`await`, `fetch`.
- **The DOM:** events, delegation, building UI without a framework.

**Build:** a vanilla-JS app that calls a public API, such as weather or books. Include search, loading and error states, and save data to `localStorage`.

**You are ready when** you can predict the order of `console.log` output in a snippet that mixes `setTimeout`, promises and synchronous code.

## Month 3 · TypeScript and React

**Learn**
- **TypeScript:** types, generics, unions and narrowing. See [the TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html).
- **React:** components, props, state, effects, lists and keys, lifting state up. See [react.dev/learn](https://react.dev/learn).
- **Forms,** controlled inputs and validation.

**Build:** rebuild the month 2 app in React with TypeScript, then add routing and a favourites page.

**You are ready when** you can explain when an effect runs, and why you usually do not need one.

## Month 4 · Real applications

**Learn**
- **Server state:** fetching, caching, invalidation, optimistic updates.
- **A full-stack framework:** routing, server rendering, data loading. See the [Next.js learn course](https://nextjs.org/learn), or the equivalent for your framework.
- **Styling at scale:** CSS modules or [Tailwind CSS](https://tailwindcss.com/docs), and a small design system.
- **Authentication flows** on the client.

**Build:** a full-stack app with sign-in, a dashboard, create and edit forms, and pagination. Deploy it.

**You are ready when** your app handles slow networks, empty states and errors on every screen.

## Month 5 · Quality: accessibility, performance, tests

**Learn**
- **Accessibility:** keyboard navigation, focus management, ARIA only when needed, colour contrast. See [web.dev: Learn accessibility](https://web.dev/learn/accessibility) and [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/).
- **Performance:** [Core Web Vitals](https://web.dev/articles/vitals), bundle size, code splitting, image formats.
- **Testing:** component tests with [Testing Library](https://testing-library.com/docs/), end-to-end tests with [Playwright](https://playwright.dev/docs/intro).

**Build:** audit your month 4 app. Fix every keyboard trap and contrast failure, improve Largest Contentful Paint, and add end-to-end tests for the main flows. Write up the before and after numbers.

**You are ready when** you can use your whole app with only a keyboard.

## Month 6 · Depth and interviews

**Learn**
- **How browsers render:** parsing, layout, paint, compositing, and why some CSS is cheap to animate.
- **State management trade-offs,** and rendering patterns: CSR, SSR, SSG, streaming.
- **Frontend system design:** an autocomplete widget, an infinite feed, a design system, offline support.
- **Interview practice:** build a component in 45 minutes while talking, such as a modal, tabs or a data table with sorting.

**Build:** a small open-source component, such as an accessible combobox, with docs, tests and a demo page.

---

## Your portfolio after 6 months

1. A deployed full-stack app with tests and an accessibility and performance write-up.
2. One reusable open-source component.
3. Clean, readable code on GitHub, with READMEs that show screenshots.
