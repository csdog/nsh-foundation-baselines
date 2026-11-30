# NSH Foundation UI baselines

Each platform directory contains approved NSH screenshots. Verifiers pin
this repository to a full commit SHA. The `shadcn-baselines` submodule
provides upstream screenshots for manual reference.

## Initial Web and Linux set

The 288 Web and 16 Linux images were imported byte-for-byte from the
approved references in the NSH workspace. Fresh captures of NSH Foundation
`1cf41198376465779284b0b424dbd35e9c070621` passed all 304 comparisons.
Review included the Web and Linux screenshot overviews and the per-case
report. The upstream submodule was pinned to
`3d48a3317291a3d33ae3102542b3120973aad043` for that review.

| Platform | Capture environment |
| --- | --- |
| Web | Chromium 151.0.7922.34, DejaVu, UTC, 1×, desktop and phone viewports, light and dark, `nsh.7372f1255f.wasm` |
| Linux | Debian 13, GTK 4.18.6, GStreamer 1.26.2, Cairo, Xvfb at 96 DPI, light and dark |

## Linux capture refresh

The refreshed Linux set uses DejaVu Sans, a 1200 ms settling interval after
interaction, and GTK caret blinking disabled for Textarea. All 16 cases
matched pixel-for-pixel across two independent captures. The two Textarea
cases were recaptured after disabling caret blinking. The gallery source
remains `1cf41198376465779284b0b424dbd35e9c070621`. The capture and renderer
settings are documented in the source changes through `e3c7a2b`.

## Additional Web component states

The additional 28 screenshots cover nested Drawer, Carousel first and last
slides and RTL, keyboard-focused and disabled Switch, and open Popover.
Each state was captured in both themes at desktop and phone widths and
matched pixel-for-pixel across independent browser sessions.

## Android gesture set

The first Android set covers dismissing Drawer by dragging and advancing
Carousel by swiping, each in light and dark themes. All four 1080 × 2400
captures matched pixel-for-pixel on API 35 with the Pixel 6 emulator.
[GitHub Actions capture and review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46411014645)

The expanded Android run also captured all 20 default cases twice with
matching pixels. The additional 16 images cover Accordion, Blocks,
Carousel navigation, Create, open Drawer, Installation, Switch, and
Textarea in both themes.
[Expanded capture and review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46421709547/attempts/2)

## iOS simulator set

The first iOS set covers the same Drawer and Carousel interactions in light
and dark themes. All four 1320 × 2868 captures matched pixel-for-pixel on the
iPhone 16 Pro Max simulator.
[GitHub Actions capture and review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46407819082)

Thirteen more screenshots had matching first captures across two independent
simulator jobs. The gallery UI was unchanged between the source revisions.
[First simulator job](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46423020272)
· [Second simulator job](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46430490985)

The full review passed 20 cases in each capture pass, with every pair matching
pixel-for-pixel. It provided the Accordion light and both Textarea references,
bringing the iOS set to 20 screenshots.
[Full simulator review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46440327977)

## Windows desktop set

The first Windows set covers Accordion in light and dark themes. Both
pairs matched pixel-for-pixel on the hosted Windows Server 2025 runner.
The runner captured a 1028 × 749 window.
[GitHub Actions capture and review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46411978340)

The expanded Windows set contains 16 screenshots. Fifteen pairs matched
pixel-for-pixel in the expanded review. The first light-theme Blocks captures
from two independent hosted jobs also matched pixel-for-pixel. Within each
job the second capture differed by four antialiased pixels on the copy icon.
The baseline uses the first capture. [Expanded review](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46420891164)
· [Independent Blocks capture](https://github.com/csdog/nsh-foundation-baselines/actions/runs/46426123012)

The private UI baseline workflow accepts a source commit SHA and a platform.
Jobs use GitHub-hosted runners. Linux runs in Debian 13 with Xvfb. Windows
uses the Windows desktop host. The mobile jobs use an Android API 35
emulator and the Xcode simulator.
The workflow resolves the selected branch to one commit SHA before capture.
All platforms in a publication review use the same resolved revision.
Download the `<platform>-ui-report` artifact for screenshots and diagnostics.

The **Publish NSH UI baselines** workflow reviews an exact component on its
planned platforms. It repeats captures, checks complete candidate manifests,
and generates the affected `Index.md` files. Publishing requires an approved
source commit on the source repository's `main` branch. The job creates a
baseline PR and uses the normal GitHub merge path so branch rules apply.
Enable PR creation for the repository's workflow token, or configure
`NSH_BASELINES_WRITE_TOKEN` in this repository with Contents and Pull requests
write access for publication.
