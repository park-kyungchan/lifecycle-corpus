---
title: "Documentation | Custom widgets > Dark theme support"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/dark-theme/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Dark theme support

Custom widgets can use the [`prefers-color-scheme` ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme) CSS media feature to detect the [`color-scheme` ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme) of the parent application and apply appropriate styles.

```css
.container {
    background: white;
}

@media (prefers-color-scheme: dark) {
    .container {
        background: black;
    }
}
```

Additionally, the [`window.matchMedia()` ↗](https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia) method can be used to detect the color scheme from JavaScript, for example to apply a theme to a component library.

```tsx
const Component: React.FC = () => {
    const isDarkTheme = useDarkTheme();
    return <Theme appearance={isDarkTheme ? "dark" : "light"}>...</Theme>;
};

const useDarkTheme = () => useMediaQuery("(prefers-color-scheme: dark)");

const useMediaQuery = (query: string) => {
    const [matches, setMatches] = useState(false);

    const handleChange = (e: MediaQueryListEvent) => setMatches(e.matches);

    useEffect(() => {
        const mediaQueryList = window.matchMedia(query);
        setMatches(mediaQueryList.matches);
        mediaQueryList.addEventListener("change", handleChange);
        return () => {
            mediaQueryList.removeEventListener("change", handleChange);
        };
    }, [query]);

    return matches;
};
```
