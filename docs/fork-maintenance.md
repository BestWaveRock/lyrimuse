# Fork maintenance / Fork 维护规程

This repository is the BestWaveRock fork of
[Yudaotor/lyrimuse](https://github.com/Yudaotor/lyrimuse), improved with
single-file album lyrics recognition (identifying the tracks inside a
single-file album or compilation, e.g. a Navidrome CD rip with no `.cue`
file or chapters, via the Apple catalog first and MusicBrainz second).
It is maintained as an independent release line under GPL-3.0; upstream
copyright notices are kept intact.

本仓库是 [Yudaotor/lyrimuse](https://github.com/Yudaotor/lyrimuse) 的
BestWaveRock fork，在上游基础上增加了单文件专辑歌词识别（识别单文件
专辑/合集内部的曲目，例如没有 `.cue` 和章节信息的 Navidrome CD 合集；
先查 Apple 曲库，再查 MusicBrainz）。本 fork 按 GPL-3.0 独立维护发行，
保留上游的版权声明。

## Branches / 分支

- `main` — the fork release branch: upstream `dev` + the single-file album
  feature + the fork-only patch layer (workflows, update feed and keys,
  attribution, this document). Scheduled workflows only run from the
  default branch, so releases are cut from here.
- `feat/single-file-album-lyrics` — serves upstream PR #151 only. Fork-only
  changes must never land on it, and it is never merged back from `main`.
  Once the PR is merged upstream, the feature arrives through the daily
  sync and this branch can be retired.

- `main` —— fork 发行分支：上游 `dev` + 单文件专辑功能 + fork 专属补丁层
  （workflow、更新源与密钥、署名标注、本文档）。定时 workflow 只在默认
  分支上跑，发版从这里出。
- `feat/single-file-album-lyrics` —— 只服务上游 PR #151。fork 专属改动
  绝不能进这个分支，也永不从 `main` 回流。PR 被上游合并后，功能随每日
  同步自然进来，此分支即可退役。

## Versioning / 版本号

The fork versions independently from upstream, starting at `v2.0.0`
(the bundle identifier is unchanged, so the number must stay above
upstream's 1.16.0 line for Sparkle to offer updates). Tag shapes are the
ones the existing tooling accepts: `vX.Y.Z` or
`vX.Y.Z-(alpha|beta|rc).N`.

- Daily syncs publish prereleases on the next release's baseline:
  after `v2.0.0`, dailies are `v2.1.0-beta.N`, N only ever increasing
  (beta N is capped at 399 by `build-version.sh`).
- When upstream publishes a stable release, the fork promotes the
  baseline to a stable release (`v2.1.0`), then moves the daily baseline
  to the next minor (`v2.2.0-beta.1`).
- A baseline that has shipped betas never goes backwards; a published
  version number is never reused. A failed release burns its number:
  fix on `main` and ship N+1.

fork 版本号独立于上游，从 `v2.0.0` 起（bundle id 不变，号码必须高于
上游 1.16.0 一线，Sparkle 才会推送更新）。tag 形态沿用现有工具链的
校验：`vX.Y.Z` 或 `vX.Y.Z-(alpha|beta|rc).N`。

- 每日同步发下一个正式版基线上的预发布：`v2.0.0` 之后每日版为
  `v2.1.0-beta.N`，N 只增不减（beta 的 N 上限 399，见
  `build-version.sh`）。
- 上游发正式版时，fork 把基线晋升为正式版（`v2.1.0`），随后每日基线
  切到下一个 minor（`v2.2.0-beta.1`）。
- 发过 beta 的基线不可回退；已公开的版本号永不重用。发版失败就烧掉
  这个号：在 `main` 上修复，发 N+1。

## Daily sync / 每日同步

Run once a day (Muse scheduled task `lyrimuse-fork-daily-sync`, late
morning Asia/Shanghai; report only on a new release or a blocker):

1. Fetch `upstream/dev`. If `main` already contains it and the tree is
   unchanged since the last published tag, stop — no empty release.
2. Merge `upstream/dev` into `main`. Generated-file conflicts
   (READMEs, feature lists, the localization catalog, the
   quick-controls ledger) are resolved by union/regeneration, keeping
   both sides' entries; the fork patch layer files keep the fork side.
   `CHANGELOG.md` keeps both sides' sections, fork sections on top.
   If a conflict cannot be resolved cleanly, stop, do not tag, and
   report the conflicting files. Never force-push, never auto-pick a
   side for code conflicts.
3. Verify before pushing: Swift selftest, `swift build`, Go
   test/vet with `-tags devtools`, `gen-feature-list.py --check`,
   `check-quick-controls.py`, `check_strings_parity.py`.
4. Push `main`, then tag the daily prerelease (annotated tag, bilingual
   notes: upstream changes since the last fork release plus fork
   changes; English at least 200 characters, Chinese at least 80,
   every bullet in both languages). Run
   `.github/scripts/check_release_tag.sh <tag>` locally before pushing
   the tag. Push `main` first, then the tag.
5. Watch the Release run. macOS runners queue: a run cancelled while
   waiting for a machine is retried automatically by the retry
   workflow (and can be rerun by hand); a run that fails on real errors
   stops the release — fix on `main`, burn the number, ship N+1, and
   report. Confirm the GitHub Release and its assets (dmg/zip/tar.xz,
   appcast.xml) are actually published before reporting success.

每天跑一次（Muse 定时任务 `lyrimuse-fork-daily-sync`，北京时间上午
稍晚；只在发了新版或遇到阻塞时报告）：

1. 拉取 `upstream/dev`。若 `main` 已包含它、且相对上一个已发布 tag
   树无变化，停——不发空版。
2. 把 `upstream/dev` 合入 `main`。生成文件冲突（各语言 README、功能
   清单、本地化目录、快捷操作台账）按取并集/重新生成解决，两边条目
   都保留；fork 补丁层文件保留 fork 侧。`CHANGELOG.md` 两边节都保留，
   fork 节在最上。冲突解不干净就停发、不打 tag、报告冲突文件。绝不
   force-push，代码冲突绝不自动选边。
3. 推送前验证：Swift selftest、`swift build`、Go test/vet
   （`-tags devtools`）、`gen-feature-list.py --check`、
   `check-quick-controls.py`、`check_strings_parity.py`。
4. 先推 `main`，再打每日预发布 tag（annotated，双语说明：自上个 fork
   版本以来的上游变更 + fork 变更；英文至少 200 字、中文至少 80 字，
   每条中英齐全）。推 tag 前本地跑
   `.github/scripts/check_release_tag.sh <tag>`。先推 `main`，后推 tag。
5. 盯 Release 运行。macOS runner 会排队：等机器时被取消的运行由自动
   重试 workflow 重跑（也可手动 rerun）；真错误失败则停发——在 `main`
   上修复、烧掉该号、发 N+1，并报告。确认 GitHub Release 与资产
   （dmg/zip/tar.xz、appcast.xml）真实发布后才报成功。

## Stable releases / 正式版

When upstream tags a stable release: sync as above (keeping upstream's
CHANGELOG section as history), write the fork section at the top of
`CHANGELOG.md` (download table and links pointing at this fork, thanks
to upstream in Contributors), commit, then tag from the changelog
section so tag message and section match verbatim:

```sh
.github/scripts/changelog_section.sh v<version> > /tmp/notes.md
git tag -a v<version> <verified-commit> -F /tmp/notes.md
bash .github/scripts/check_release_tag.sh v<version>
```

Release notes always state the upstream baseline (upstream version and
`dev` commit) and the fork delta (single-file album lyrics recognition
and any fork-only fixes), in both languages.

上游打正式版 tag 时：按上面同步（上游 CHANGELOG 节原样保留作历史），
在 `CHANGELOG.md` 顶部写 fork 节（下载表与链接指向本 fork，贡献者节
致谢上游），提交后用 changelog 节打 tag，保证 tag 说明与该节逐字一致
（命令同上）。发布说明固定写明上游基线（上游版本与 `dev` 提交）和
fork 增量（单文件专辑歌词识别及 fork 专属修复），双语。

## Packaging and updates / 打包与更新

- Actions build on `macos-15` with Xcode 26.3 selected explicitly
  (the image default SDK is too old for the Liquid Glass APIs;
  `package.sh` refuses SDK < 26). Live Activity components are off in
  the fork (they need the macOS 27.3 SDK); the app hides that section
  by itself.
- Signing uses the fork's self-signed "Lyrimuse Release Signing"
  certificate; Sparkle updates are signed with the fork's EdDSA key and
  served from this repository's Releases
  (`releases/latest/download/appcast.xml` for stable, the beta channel
  for prereleases). Secrets live only in GitHub Actions secrets and the
  maintainer's local backup; never commit or print them.
- Telemetry does not phone home to upstream from fork builds, and
  there is no R2 mirror, Discord announcement, or itch.io push.

- Actions 在 `macos-15` 上打包，并显式选 Xcode 26.3（镜像默认 SDK
  太旧，编不过液态玻璃 API；`package.sh` 拒绝 SDK < 26）。fork 关闭
  Live Activity 附加件（需要 macOS 27.3 SDK），App 会自行隐藏该设置
  区。
- 签名用 fork 自己的自签名证书 "Lyrimuse Release Signing"；Sparkle
  更新用 fork 的 EdDSA 密钥签名，从本仓库的 Releases 分发（正式版走
  `releases/latest/download/appcast.xml`，预发布走 beta 通道）。密钥
  只存在 GitHub Actions secrets 与维护者本地备份里，绝不提交、绝不
  打印。
- fork 构建的遥测不回连上游；没有 R2 镜像、Discord 公告和 itch.io
  推送。

### Local packaging fallback / 本地打包兜底

If macOS runners stay queued through repeated auto-retries (jobs
cancelled in the queue at ~15 minutes), package locally on the
maintainer's Mac with the same inputs and upload with `gh`:

1. Check out the exact tagged commit; import the fork signing
   certificate from the local secret backup into a temporary keychain
   (same "Lyrimuse Release Signing" identity as Actions).
2. Fetch media-control (`lyrimuse/scripts/fetch-media-control.sh
   arm64_sonoma`), install `xz` (and `dmgbuild` if available), then
   `LYRIMUSE_VERSION=<version> ./lyrimuse/package.sh` — the same script
   Actions runs; it produces the 9 release assets plus symbols in
   `lyrimuse/dist/`.
3. Generate `appcast.xml` exactly as the workflow's publish job does
   (two items, arm64 first with `hardwareRequirements`, enclosures
   under this repo's `releases/download/<tag>/`), sign both archives
   with the fork Sparkle private key via `sign_update`, and validate
   with `.github/scripts/check_appcast.py --deltas <empty file>`.
4. Create the Release with `gh release create <tag>` using the display
   notes (`compose_release_notes.py` output) and upload the 9 assets
   plus `appcast.xml` (symbols stay local). If a release already
   exists, upload with `--clobber` instead of creating a duplicate.
5. Verify: asset names/sizes on the Release, checksums,
   `releases/latest/download/appcast.xml` enclosures and signatures,
   and the app's version/`SUFeedURL` inside the archive.

Conflict safety: cancel the in-flight Actions run before publishing
locally. If an Actions run still reaches Publish afterwards, its
"Make sure the release is still unpublished" gate
(`check_release_unpublished.sh`) fails before anything uploads, so
locally published assets are never overwritten; that run failing is
expected and harmless. The same fallback applies to daily-sync
prereleases when the queue times out.

若 macOS runner 多轮自动重试仍排队超时（job 排队约 15 分钟被取消），
在维护者的 Mac 上用相同输入本地打包并用 `gh` 上传：

1. 切到 tag 指向的确切提交；从本地密钥备份把 fork 签名证书导入临时
   钥匙串（与 Actions 同一个 "Lyrimuse Release Signing" 身份）。
2. 取 media-control（`lyrimuse/scripts/fetch-media-control.sh
   arm64_sonoma`），装好 `xz`（有条件再装 `dmgbuild`），然后跑
   `LYRIMUSE_VERSION=<版本> ./lyrimuse/package.sh`——与 Actions 同一
   脚本，产出 9 个发布资产加符号包到 `lyrimuse/dist/`。
3. 按 workflow publish job 的同一方法生成 `appcast.xml`（两个 item，
   arm64 在前带 `hardwareRequirements`，enclosure 指向本仓库
   `releases/download/<tag>/`），用 fork Sparkle 私钥经
   `sign_update` 签两个更新包，并用
   `.github/scripts/check_appcast.py --deltas <空文件>` 校验。
4. 用 `gh release create <tag>` 建 Release（说明用
   `compose_release_notes.py` 的展示说明），上传 9 个资产加
   `appcast.xml`（符号包只留本地）。Release 已存在则
   `--clobber` 补齐/覆盖，不重复创建。
5. 验证：Release 资产名称/大小、校验和、
   `releases/latest/download/appcast.xml` 的 enclosure 与签名、
   包内 App 版本与 `SUFeedURL`。

冲突安全：本地发布前先取消在飞的 Actions run。若之后仍有 Actions
run 走到 Publish，其 "Make sure the release is still unpublished"
闸门（`check_release_unpublished.sh`）会在上传任何东西之前失败，
本地发布的资产不会被覆盖；该 run 失败是预期且无害的。每日同步预
发布排队超时时同样适用此兜底。
