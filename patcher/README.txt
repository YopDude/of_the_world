Of the World 日本語化パッチ（非公式ファン翻訳）
=====================================================

Temmie Chang さんのゲームボーイカラー用ゲーム『Of the World』を日本語で遊ぶための
非公式ファン翻訳パッチです。

※ このパッチは作者（Temmie Chang さん）公認・公式のものではありません。
  パッチについての質問や不具合報告は、作者さんではなく下記の連絡先へお願いします。
※ ゲーム本体（ROM）は含まれていません。ゲームは作者さんの itch.io ページから入手してください。


■ 必要なもの
-------------
・英語版『Of the World』の .gbc ファイル（作者さんの itch.io ページで配布されている最新版）
  ほかのバージョンには使えません。ゲームが更新されたときは、パッチもあとから更新します。


■ パッチの当て方
-----------------
方法1：パッチャーページ（いちばん簡単）
  1. パッチャーページを開く： https://yopdude.github.io/of_the_world/patcher/
  2. 「Choose ROM」で英語版の .gbc を選ぶ
  3. 「Japanese translation / 日本語化」にチェックが入っていることを確認
  4. 「Download patched ROM」で日本語版を保存
  パッチはブラウザの中だけで行われ、ファイルはどこにもアップロードされません。
  「Debug Room」にもチェックを入れると、デバッグルームから始まる版になります。
  「HUD flash fix / HUDちらつき修正」は、翻訳とは別の非公式なバグ修正です
  （部屋に入るときにHUDが一瞬ちらつくのを、ゲーム全体で直します）。使いたい人だけ
  チェックを入れてください。ゲーム本体で直ったら、この項目はなくなります。
  「Hold B to fast-forward cutscenes / Bボタン長押しでイベント早送り」と
  「Instant text / 文字を一瞬で表示」は、任意の追加機能です。早送りはイベントを飛ばさずに
  速く再生するだけで、選択肢では止まります。Bを押している間は、しゃべる音が小さくなります。
  通常のプレイや部屋の移動は速くなりません。光の点滅に敏感な方のため、場面の切り替えの
  フェードは1秒に3回以下の点滅に抑えています。
  チート（体力無限／穴に落ちない／ボスを一撃で倒す）も、使いたい人だけ選べます。
  「Eye boss fight in one lap / 目玉のボス戦を1周で」を選ぶと、目玉のボス戦で
  攻撃できる暗い部屋まで1周で行けます。「Skip the tunnel levers / トンネルのレバーを飛ばす」
  を選ぶと、地下トンネルの門がレバーを動かさなくても開きます。「Skip the void keys /
  無の世界のカギを飛ばす」を選ぶと、ひとりぼっちの少女の家のドアがカギなしで開きます。
  「Hold B to skip minigames / B長押しでミニゲームをスキップ」を選ぶと、畑・特訓・くすり作りの
  ミニゲームでBを2秒ほど押し続けると、クリアしたことになります。どれも最初はオフです。
  「おまけ」の「Play as Dragon / ドラゴンで遊ぶ」は、ヨキのかわりにドラゴンで遊べる
  お楽しみ用のMODです（歩く姿、顔グラフィック、HUDの顔）。Bボタンでボス戦の目玉を呼び出し、
  押し続けるとレーザーを撃ちます。ストーリーと文章はそのままです。これも最初はオフです。

方法2：Windows版・Linux版のアプリ（エミュレーター不要）
  パッチャーページで .gbc を読み込み、「Windows版（.exe）」か「Linux版（.AppImage）」を
  押すと、そのまま遊べるアプリができます。日本語で始まり、Escキーのメニューで日本語と英語を
  切り替えられます。アプリにはゲーム本体が入っているので、配布しないでください。
  ・Windows：「WindowsによってPCが保護されました」と出たら「詳細情報」→「実行」
  ・Linux：ファイルのプロパティで、プログラムとしての実行を許可してください

方法3：IPSパッチ
  「Of the World Japanese.ips」を、IPS対応のパッチツール
  （Rom Patcher JS、Floating IPS など）で英語版の .gbc に当ててください。
  IPSは次のページからもダウンロードできます：
  https://yopdude.github.io/of_the_world/patcher/download.html

元の .gbc は必ず別に保存しておいてください。


■ セーブについて
-----------------
・日本語版は、元のゲームとは別のファイルとして、別の場所に置いてください。
  （作者さんの案内と同じく、セーブのある .gbc に上書きしないでください）
・ほかのバージョンのセーブは引き継げないことがあります。


■ 翻訳について
---------------
・会話・メニュー・看板などの文章はすべて日本語になっています。
・ロゴ、GAME OVER、HEALTH / ITEM、ミニゲームの表示などは英語のままです。
・8×8 ドットの小さな文字で読めるように、漢字は読みやすいものだけを使っています。


■ 誤字・おかしな訳の報告
-------------------------
見つけたら Discord で教えてください。スクリーンショットがあると助かります。
・Discord： https://discord.gg/waYD7ygfg
どの場面か（だれのセリフか、どこで見たか）と、表示された文章を添えてください。


■ クレジット
-------------
ゲーム       Temmie Chang『Of the World』
日本語訳     yopdude（辞書と翻訳ツールを多用しています）
フォント     美咲ゴシック（門真なむ さん / littlelimit.net）

=====================================================

Of the World Japanese patch (unofficial fan translation)
==============================================================

An unofficial fan translation that lets you play Temmie Chang's Game Boy Color game
"Of the World" in Japanese.

* This patch is not made or endorsed by Temmie Chang. Please send questions and
  bug reports about the patch to the contacts below, not to her.
* The game itself (the ROM) is not included. Get the game from Temmie's itch.io page.


What you need
-------------
- The English "Of the World" .gbc file: the latest version on Temmie's itch.io page.
  The patch does not work with other versions. When the game is updated, the patch
  will be updated too.


How to patch
------------
Option 1: the patcher page (easiest)
  1. Open the patcher page: https://yopdude.github.io/of_the_world/patcher/
  2. Click "Choose ROM" and pick your English .gbc
  3. Make sure "Japanese translation / 日本語化" is ticked
  4. Click "Download patched ROM"
  Patching happens in your browser; nothing is uploaded anywhere.
  Tick "Debug Room" as well if you want a version that starts in the debug room.
  "HUD flash fix" is an optional, unofficial bug fix, separate from the translation:
  it stops the HUD flashing for a moment when you walk into a room, across the whole
  game. Tick it only if you want it; it will be removed once the
  game fixes this itself.
  "Hold B to fast-forward cutscenes" and "Instant text" are optional extras.
  Fast-forward plays cutscenes faster without skipping anything, and stops at choices;
  the talking beeps are quieter while you hold B. Normal play and room transitions
  are never sped up, and for photosensitive players fades between scenes are kept
  under 3 flashes a second.
  Cheats (infinite health, no falling into holes, one-hit bosses) are there too, all
  off unless you tick them. "Eye boss fight in one lap" lets you reach the dark room
  in the eye boss fight after one lap instead of two, and "Skip the tunnel levers"
  opens the underground tunnel gates without the lever puzzle. "Skip the void keys"
  opens the door to the lonely girl's house without the five keys. "Hold B to skip
  minigames" finishes the garden, Zera's training or Claire's potion minigame as won
  when you hold B for about 2 seconds. (All off unless ticked.)
  Under "Fun", "Play as Dragon" is a just-for-fun mod: you play as Dragon instead of
  Yoki (his sprite, portraits and HUD face). Press B to summon the eye from his boss
  fight and keep holding it to fire a laser. The story and text are unchanged. Also off
  unless ticked.

Option 2: a Windows or Linux app (no emulator needed)
  Load your .gbc on the patcher page and click "Windows app (.exe)" or
  "Linux app (.AppImage)" to get an app that's ready to play. It starts in Japanese,
  and the Esc menu switches between Japanese and English. The app contains the game,
  so please don't share it.
  - Windows: if "Windows protected your PC" appears, click "More info", then "Run anyway".
  - Linux: allow the file to run as a program in its properties.

Option 3: the IPS patch
  Apply "Of the World Japanese.ips" to your English .gbc with any IPS
  patcher (Rom Patcher JS, Floating IPS, ...). The IPS is also on this page:
  https://yopdude.github.io/of_the_world/patcher/download.html

Keep a clean copy of your original .gbc.


Saves
-----
- Keep the Japanese version as a separate file in a different location, as Temmie
  advises for new versions; don't overwrite a .gbc that has a save.
- Saves from other versions may not carry over.


About the translation
---------------------
- All dialogue, menus and signs are in Japanese.
- The logo, GAME OVER, HEALTH / ITEM and the minigame HUDs stay in English.
- Only kanji that are readable in the game's tiny 8x8 font are used.


Reporting a typo or an odd line
-------------------------------
Let me know on Discord; a screenshot helps:
- Discord: https://discord.gg/waYD7ygfg
Include where you saw it (who says it, which scene) and the text on screen.


Credits
-------
Game                  "Of the World" by Temmie Chang
Japanese translation  yopdude (with heavy usage of dictionaries and translation tools)
Font                  Misaki Gothic by Num Kadoma (littlelimit.net)
