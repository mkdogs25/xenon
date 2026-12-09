<div align="center">
    <img src="resources/branding/app_icon/raw.png"
        title="Xenon" alt="Xenon browser logo" width="120" />
    <h1>Xenon</h1>
    <p><strong>Inert to tracking. Illuminating the web.</strong></p>
    <p>A privacy-focused browser built on Chromium and the Helium project.</p>
</div>

## Project status

Xenon is an early-stage browser project. It is not yet ready for general use.
The current development branch is `xenon-ui-foundation`; the default
`main` branch remains the upstream-derived baseline.

## Design direction

- Privacy and clarity by default, without unnecessary browser chrome.
- A vertical, rounded tab sidebar with pinned tabs and favourites.
- Spaces built on saved tab groups for separating browsing contexts.
- Favourites backed by the native bookmarks library.
- Clean up other tabs by hibernating background tabs without closing them.
- A calm, customisable new-tab page with a live clock, search, shortcuts, wallpaper and accent colour.
- Lavender as the default accent, with user-selectable alternatives.
- A coherent Xenon identity across the browser, settings and Linux packages.

## Building on Linux

The Linux build uses the upstream Helium Linux packaging infrastructure with
this repository checked out as `helium-chromium`.

The manual GitHub Actions workflow is available at
[Actions → Build Xenon for Linux](https://github.com/mkdogs25/xenon/actions/workflows/build-linux.yml).
It targets x86_64. The workflow is experimental until a full build completes
and its artifacts have been tested.

For local patch validation, use the repository's CI workflow. Chromium source
and dependency archives are pinned by this repository's configuration.

## Upstream and acknowledgements

Xenon is based on [Helium](https://github.com/imputnet/helium), which is built
on [Chromium](https://www.chromium.org/). Xenon retains the upstream licenses
and attribution for code and patches that it incorporates.

Additional patches originate from projects including ungoogled-chromium,
Inox, Debian, Bromite, Iridium and Brave. Their respective licenses remain
applicable to the imported work.

## Contributing and licensing

Xenon is currently under active development. See [LICENSE](LICENSE) for the
license terms inherited from the upstream project and its imported components.
