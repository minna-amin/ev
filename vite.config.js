import { defineConfig } from 'vite'

export default defineConfig({
  // GitHub Pages serves the site from a subfolder (username.github.io/repo-name/),
  // so asset paths must be relative instead of starting at the domain root.
  base: './',
})
