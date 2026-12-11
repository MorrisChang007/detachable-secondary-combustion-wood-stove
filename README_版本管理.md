# 版本管理說明（D:\AI\Muse\FreeCad\Test01）

這個資料夾是你的工作目錄。Muse 這邊的鏡像在 `~/workspace/freecad_demo/Test01/`，
檔案要你自己下載、存到 D 槽，Muse 寫不進你的 D 槽。

## 一句話原則

**原始檔進 Git，生成物是跑程式生出來的。改壞了，改回程式、重跑一次就回來了。**

- 原始檔：`build_wood_stove.py`、`build_sheetmetal_sm.py`、`build_bracket.py`
- 生成物：`.FCStd`、`.step`、`.stl`、DXF
- 這個資料夾的 Git 設定是全部進 Git，這樣你 checkout 一個 tag 就能直接拿 DXF 去切，不用重跑 FreeCAD。
- 只有備份和快取不進 Git，見 `.gitignore`。

## 第一次使用（只做一次，在 D 槽那個資料夾裡）

在 Windows 終端機（PowerShell 或 cmd）執行：

```bat
cd D:\AI\Muse\FreeCad\Test01
git init
git add .
git commit -m "v1.0 方形 TLUD，200x200x200，零焊接"
git tag v1.0
```

如果你還沒裝 Git，先裝 Git for Windows，裝完再跑上面四行。
Muse 這邊的鏡像已經先幫你 `git init` 並 commit 了一次 v1.0，
你把整個資料夾（含隱藏的 `.git`）複製到 D 槽，就不用再 `git init`。

## 平常改版（每次改都要這樣做）

1. 改程式或 Params，不要直接改 `.FCStd` 裡的尺寸（下次重跑會被蓋掉）。
2. 跑一次建置程式驗證，例如：
   ```bat
   freecadcmd build_wood_stove.py
   ```
   通過了再往下走，沒通過就先修程式，不要 commit。
3. 寫一行變更紀錄到 `CHANGELOG.md`：日期、版本、改了什麼、為什麼改、驗證結果。
4. 提交：
   ```bat
   git add .
   git commit -m "v1.1 把二次風孔從 D6 改成 D5，原因是：___"
   git tag v1.1
   ```

## 改壞了，怎麼 undo

**情況一：還沒 commit，只是程式改壞了**
```bat
git checkout -- build_wood_stove.py
```
再重跑一次程式，檔案就回來了。

**情況二：已經 commit 了，想回到上一版**
```bat
git log --oneline
git checkout v1.0 -- build_wood_stove.py
```
再重跑一次程式。不要用 `git reset --hard`，除非你確定不要現在的改動。

**情況三：在 FreeCAD 圖形介面裡改模型**
Ctrl+Z / 編輯 → 復原可以用，但關掉檔案再打開就沒了，
而且重跑程式蓋掉 `.FCStd` 也救不回來。所以圖形介面的改動，
事後一定要回寫到 `build_*.py` 或 Params，再 commit 一次。

## 切雷射的規則

- 只切有打 `tag` 的版本，例如 `v1.0`、`v1.1`。
- 不要切中間還沒驗證、還沒 commit 的版本。
- 先切一個角落接頭試裝（卡槽 2.2 mm、間隙 0.2 mm），合了再切整張板。
- 切之前用 `git status` 看一下，確定工作目錄是乾淨的，沒有未提交的改動。

## 不想用 Git 的手動版

- 不要直接覆蓋，改一次就複製一份到 `versions/v1.0/`、`versions/v1.1/`。
- 檔名加版本：`wood_stove_v1.0.FCStd`、`wood_stove_v1.1.FCStd`。
- 一樣要在 `CHANGELOG.md` 寫一行。
- 這個資料夾裡有 `save_version.py`，跑 `python save_version.py v1.1` 會幫你把
  目前的木柴爐檔案複製一份快照到 `versions/v1.1/`。

## 檔案對照

| 檔案 | 是什麼 | 改它的時候 |
|---|---|---|
| `build_wood_stove.py` | 木柴爐原始程式 | 改尺寸、結構、孔位都在這裡 |
| `build_sheetmetal_sm.py` | 鈑金示範件原始程式 | 同上 |
| `build_bracket.py` | 安裝板示範件原始程式 | 同上 |
| `wood_stove.FCStd` | 生成物，參數化模型 | 不要直接改，重跑程式產生 |
| `wood_stove.step` | 生成物，組裝實體 | 同上 |
| `wood_stove_*.dxf` | 生成物，雷射切割圖 | 同上，1:1 mm |
| `CHANGELOG.md` | 變更紀錄 | 每次改版寫一行 |
| `.gitignore` | Git 忽略清單 | 通常不用改 |
