# Estuary JP

A fork of Kodi's default [Estuary](https://github.com/xbmc/xbmc/tree/master/addons/skin.estuary) skin with [Source Han Sans JP](https://github.com/adobe-fonts/source-han-sans) baked in, providing a stylish Japanese-enabled font with full accent support for a multilingual experience. All seven font weights are available for customization directly from Kodi's font picker.

Kodi のデフォルトスキン [Estuary](https://github.com/xbmc/xbmc/tree/master/addons/skin.estuary) のフォークです。[源ノ角ゴシック（Source Han Sans JP）](https://github.com/adobe-fonts/source-han-sans)を組み込み、日本語および多言語のアクセント記号を美しく表示します。7つのフォントウェイトからお好みのスタイルをKodiのフォント設定で選択できます。

## Font weights / フォントウェイト

Available under **Settings → Interface → Skin → Fonts**:

| Weight     | 日本語名                     |
| ---------- | ---------------------------- |
| ExtraLight | 源ノ角ゴシック JP ExtraLight |
| Light      | 源ノ角ゴシック JP Light      |
| Normal     | 源ノ角ゴシック JP Normal     |
| Regular    | 源ノ角ゴシック JP Regular    |
| Medium     | 源ノ角ゴシック JP Medium     |
| Bold       | 源ノ角ゴシック JP Bold       |
| Heavy      | 源ノ角ゴシック JP Heavy      |

## Installation

1. Download the zip from the [latest release](../../releases/latest).
2. In Kodi: **Settings → Add-ons → Install from zip file**, select the downloaded zip.
3. Go to **Settings → Interface → Skin**, select **Estuary JP**.

## インストール

1. [最新リリース](../../releases/latest)からzipファイルをダウンロードします。
2. Kodi で **設定 → アドオン → zipファイルからインストール** を選択し、ダウンロードしたzipを指定します。
3. **設定 → インターフェース → スキン** で **Estuary JP** を選択します。

## Syncing with upstream Estuary

This fork tracks Kodi's built-in [Estuary skin](https://github.com/xbmc/xbmc/tree/master/addons/skin.estuary). The JP-specific diff is intentionally small (Font.xml + language strings + addon.xml identity) so that rebasing on a new Kodi release is low-friction.

### What's different from upstream

| File | Change |
|------|--------|
| `xml/Font.xml` | 6 Source Han Sans JP fontsets appended after the default Arial entry |
| `language/resource.language.en_gb/strings.po` | 7 font name strings added (#31616–#31622) |
| `language/resource.language.ja_jp/strings.po` | Japanese translations for those 7 strings |
| `addon.xml` | `id`, `version`, `name`, `provider-name` changed for this fork |
| `xml/Custom_1109_TopBarOverlay.xml` | End-time line under the playback clock moved down 12px (`top` 74 → 86) |
| `fonts/SourceHanSansJP-*.ttf` | `head` bounding box clamped by `tools/fix_font_bbox.py` (otherwise Kodi draws text too low and it overlaps) |

**Skin string ID rule:** all skin-specific strings must use IDs in the range **31000–31999**. Kodi's `IsSkinStringId()` hard-codes this range; anything outside it is looked up in Kodi's core strings instead of the skin's language files and will render blank.

### Syncing to a new Kodi release

Last synced to **`22.0rc2-Piers`** (xbmc `d686683a55`). Upstream history isn't shared with this repo, so apply upstream's diff from the last synced tag to the new one, from a local clone of [xbmc](https://github.com/xbmc/xbmc):

```bash
git -C ../xbmc fetch origin tag <new-tag> --no-tags
git -C ../xbmc diff --binary 22.0rc2-Piers <new-tag> --relative=addons/skin.estuary > estuary.patch
git apply --index -3 estuary.patch   # conflicts only where upstream touched a JP-modified file
```

Then update the "Last synced" tag above. Pick a tag whose `xbmc.gui` version your Kodi provides: Estuary on master can require a newer one than the latest release.

After syncing:
1. Check if upstream bumped the `xbmc.gui` version in its `addon.xml` — update `<import addon="xbmc.gui" version="..."/>` if needed, keeping it at the **lowest** version that covers required features so the skin works on the current and previous Kodi release.
2. Run a quick smoke-test: install the skin in Kodi, open **Settings → Interface → Skin → Fonts**, confirm all 8 font entries have labels.

## Credits / クレジット

- **Estuary skin** by phil65, Ichabod Fletchman (CC BY-SA 4.0 / GPL v2.0)
- **Source Han Sans** by Adobe (SIL Open Font License 1.1)
