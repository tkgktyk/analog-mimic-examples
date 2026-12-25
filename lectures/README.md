# 講義(Analog Mimicで学ぶアナログ信号処理)

Arduino UNO R4を**測定器**(信号発生器と2chのオシロ)にして、Mimicに信号を入れ、入力と出力をPythonのノートブックでグラフにしながら学びます。
機材がなくても、GitHubでノートブックを開けば説明と結果のグラフを読めます。

[![この講義ができるまでの動画「Physical AI ― 講義が33本に増えるまで」(YouTube)](thumbnail.jpg)](https://youtube.com/shorts/JoVw1EaBjfs)

画像をクリックすると、Claudeに相談してこの講義ができるまでの様子を、ショート動画(55秒)で見られます。くわしい流れのフル版(1分49秒)は[こちら](https://youtu.be/VmD1a5W_qyg)。

> Mimicのすべてのモードの講義がそろっています(0〜7章)。8章では、受動回路(R、C、Lだけの回路)をMimicの設定で表します。Mimicを2台以上つなぐ講義は、これから足していきます。

## 必要なもの

- PC(Windows / macOS / Linux)
- Arduino **UNO R4 Minima**(推奨)。UNO R4 WiFiは対応を想定していますが未確認です。UNO R3では動きません(DACがないため)。
- Analog Mimic(MIMIC01、ファームfw-20261125以降)
- ジャンパーワイヤー、ブレッドボード

## 結線(全講義で同じ)

![結線図](schematic.svg)

A0は二股にして、MimicのAINとA1の両方につなぎます(ブレッドボードを使います)。

Mimicは、6ピン側をブレッドボードに挿して立てて使います。AIN(上を向いた3ピンのA)には、ジャンパー線でつなぎます。

![ブレッドボードに立てて挿したMimic](mimic_standing.jpg)

| UNO R4 | Mimic | 役割 |
|---|---|---|
| 5V | VCC | 電源 |
| GND | GND | |
| SDA | SDA | I²C |
| SCL | SCL | I²C |
| A0(DAC) | AIN | 信号発生器の出力 → Mimicの入力 |
| A1 | (A0につなぐ) | CH1:Mimicの入力を読み直す |
| A2 | AOUT | CH2:Mimicの出力 |

## 準備

### 1. 測定器のスケッチを書き込む(最初の1回だけ)

1. Arduino IDEのLibrary Managerで**AnalogMimic**(0.2.1以降)を入れる。
2. [`firmware/MimicLab/MimicLab.ino`](firmware/MimicLab/)を開いてUNO R4に書き込む。

### 2. Pythonの環境を作る

[uv](https://docs.astral.sh/uv/)を使います(Python本体もuvが入れます)。

```
winget install --id=astral-sh.uv -e      (Windows。macOS / Linux は uv のサイトの手順で)
cd analog-mimic-examples/lectures
uv sync
uv run jupyter lab
```

VS Codeで開く場合は、`uv sync`でできた`lectures/.venv`をノートブックのカーネルに選びます。

<details><summary>uvが使えない場合(venv + pip)</summary>

Python 3.10以降(3.12を推奨)を入れてから:

```
cd analog-mimic-examples/lectures
python -m venv .venv
.venv\Scripts\activate          (macOS / Linux は source .venv/bin/activate)
pip install -e .
jupyter lab
```
</details>

## 講義

章ごとのフォルダに分かれています。各講義はノートブック1本(例`02_filter1st/01_lpf.ipynb`)で、回路、原理、Mimicの設定、実験をまとめています。図とそのスクリプトは、同じ名前のフォルダ(`02_filter1st/01_lpf/`)にあります。

| 章 | 講義 |
|---|---|
| [0準備](00_intro/) | [0-0測定器で電圧を見る(オシロスコープ)](00_intro/00_scope.ipynb)、[0-1測定器の使い方(ボルテージフォロワ)](00_intro/01_bypass.ipynb) |
| [1増幅](01_amplifier/) | [1-1増幅回路(非反転増幅・反転増幅)](01_amplifier/01_pga.ipynb) |
| [2 1次フィルタ](02_filter1st/) | [2-1ローパスフィルタ(LPF)](02_filter1st/01_lpf.ipynb)、[2-2ハイパスフィルタ(HPF)](02_filter1st/02_hpf.ipynb)、[2-3周波数特性を測る(ボード線図)](02_filter1st/03_bode.ipynb)、[2-4オールパスフィルタ(APF)](02_filter1st/04_apf.ipynb) |
| [3 2次フィルタ](03_filter2nd/) | [3-1ローパスフィルタ(サレン・キー)](03_filter2nd/01_sk_lpf.ipynb)、[3-2ハイパスフィルタ(サレン・キー)](03_filter2nd/02_sk_hpf.ipynb)、[3-3バンドパスフィルタ(多重帰還)](03_filter2nd/03_mfb_bpf.ipynb)、[3-4ノッチフィルタ(ツインT)](03_filter2nd/04_notch.ipynb)、[3-5状態変数フィルタ](03_filter2nd/05_svf.ipynb) |
| [4時間の処理](04_time/) | [4-1積分器](04_time/01_integrator.ipynb)、[4-2微分器](04_time/02_differentiator.ipynb)、[4-3サンプル&ホールド](04_time/03_sample_hold.ipynb)、[4-4スルーレート](04_time/04_slew_rate.ipynb)、[4-5遅延(むだ時間)](04_time/05_delay.ipynb) |
| [5非線形の回路](05_nonlinear/) | [5-1比較器とシュミットトリガ](05_nonlinear/01_comparator.ipynb)、[5-2ウィンドウ比較器](05_nonlinear/02_window.ipynb)、[5-3クリッパ](05_nonlinear/03_clipper.ipynb)、[5-4整流回路](05_nonlinear/04_rectifier.ipynb)、[5-5ピークホールドとエンベロープ](05_nonlinear/05_peak_envelope.ipynb) |
| [6信号源と変調](06_source/) | [6-1発振器と定電圧](06_source/01_oscillator.ipynb)、[6-2 VCO(電圧制御発振器)](06_source/02_vco.ipynb)、[6-3ノイズ(雑音)](06_source/03_noise.ipynb)、[6-4 AMとリング変調](06_source/04_modulator.ipynb)、[6-5 PWMとV/F変換](06_source/05_pwm_vf.ipynb) |
| [7演算する回路](07_math/) | [7-1対数アンプと逆対数アンプ](07_math/01_log.ipynb)、[7-2二乗回路と平方根回路](07_math/02_square.ipynb)、[7-3実効値(True RMS)](07_math/03_rms.ipynb) |
| [8受動回路](08_passive/) | [8-1分圧と信号のグランド](08_passive/01_divider.ipynb)、[8-2 RCはしご回路と負荷効果](08_passive/02_ladder.ipynb)、[8-3 RLC直列回路](08_passive/03_rlc.ipynb) |

最初に0章(0-0、0-1)をやってください。
