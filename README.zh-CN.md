# Stick Story Studio · 火柴故事工坊

**用动作讲清一个选择，用最后一个镜头改变观众对整个故事的理解。**

一套面向 Codex 的动画制作 Skill，包含 6 个可以直接修改的 Python 场景、7 部短片和一套从分镜到审片的工作方法。也可以在命令行独立渲染。模板在本地运行，无需模型 API 密钥。

[English guide](README.md) · [下载 Skill 和全部视频](https://github.com/Viyozc/stick-story-studio/releases/tag/v1.1.0) · [导演手册](skills/stick-story-studio/references/direction.zh-CN.md) · [交叉审片](skills/stick-story-studio/references/review.zh-CN.md)

![提线断开、回头抢线、猫咪剪绳三段动画对比](media/demo.gif)

三个故事都在拍一根线。左边是通知声让人重新受控，中间是人主动追回接头，右边是猫帮狗剪断束缚。同一件道具可以有三种完全不同的含义。

## 安装

在 Codex 里发送下面这句话。

> 请使用 $skill-installer 安装 https://github.com/Viyozc/stick-story-studio/tree/v1.1.0/skills/stick-story-studio

也可以从 [Release](https://github.com/Viyozc/stick-story-studio/releases/tag/v1.1.0) 下载 stick-story-studio.zip，将其中的 stick-story-studio 文件夹放入 ~/.codex/skills/，重启 Codex。制作脚本和分镜只需 Skill，输出视频还需安装下方依赖。

## 三个可以直接试的请求

> 用 $stick-story-studio 写一个关于“忙碌与进步”的 30 秒无对白寓言。主角是两只火柴动物。只输出带时间码的分镜，不制作视频。

> 用 $stick-story-studio 基于 last 模板，把黄围巾回头接线的瞬间改成他主动剪线。先给我 24–30 秒预览和关键帧对照图。

> 用 $stick-story-studio 做一个 22 秒竖屏动画。人群跟着地上的箭头原地绕圈，一名孩子捡起箭头把它折成纸飞机。输出 MP4，静音复核故事，列出实际修过的问题。

Skill 指导助手修改场景代码、检查画面和声音。命令行工具负责渲染已有代码，不能单独把任意文字自动变成新故事。

## 作品与源码

点击片名下载完整 MP4。发布版为节省带宽缩小了画面，保留全部时长。五军和模型形象属于虚构演绎。

| 示例 | 时长 | 重点 | 可编辑场景 |
|---|---:|---|---|
| [把眼罩织成桥](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/bridge.mp4) | 22 秒 | 道具变形、群体响应 | [bridge](skills/stick-story-studio/assets/bridge) |
| [谁在操控谁](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/puppet.mp4) | 22 秒 | 亲密动作和声音回环 | [puppet](skills/stick-story-studio/assets/puppet) |
| [AI 提线木偶](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/agents.mp4) | 22 秒 | 千人场面的远近调度 | [agents](skills/stick-story-studio/assets/agents) |
| [最后一个人](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/last.mp4) | 36 秒 | 拉手、拒绝、反悔 | [last](skills/stick-story-studio/assets/last) |
| [五军争霸](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/armies.mp4) | 42 秒 | 马匹、阵型和武器接触 | [armies](skills/stick-story-studio/assets/armies) |
| [十种火柴动物](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/zoo.mp4) | 12 秒 | 十种循环动作，无声 | [zoo](skills/stick-story-studio/assets/zoo) |
| [看不见的牵引绳](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/leash.mp4) | 60 秒 | 绘景、互动、剪绳反转 | [案例拆解](skills/stick-story-studio/references/direction.zh-CN.md)，仅成片 |

| [谁在操控谁](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/puppet.mp4) | [把眼罩织成桥](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/bridge.mp4) | [牵引绳](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/leash.mp4) |
|---|---|---|
| ![提线](media/puppet.jpg) | ![架桥](media/bridge.jpg) | ![碰爪](media/leash.jpg) |
| **AI 提线木偶** | **最后一个人** | **五军争霸** |
| ![人海](media/agents.jpg) | ![最后一个人](media/last.jpg) | ![骑兵](media/armies.jpg) |

![十种动物的动作设计](media/zoo.jpg)

## 本地运行

需要 Python 3.10+、Cairo、FFmpeg 和 ffprobe。动物图鉴和五军默认显示英文。需要中文时先运行 `export STICK_LANG=zh`，并安装中文字体。以下示例适用于 macOS 或 Linux 的 POSIX shell。

```sh
git clone https://github.com/Viyozc/stick-story-studio.git
cd stick-story-studio

# macOS
brew install cairo ffmpeg
export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib:${DYLD_FALLBACK_LIBRARY_PATH:-/usr/local/lib:/usr/lib}"

# Debian / Ubuntu 请用此行替代上面两行
# sudo apt-get install python3-venv libcairo2 ffmpeg fonts-noto-cjk

python3 -m venv .venv
. .venv/bin/activate
S=skills/stick-story-studio
python -m pip install -r "$S/requirements.txt"
studio="$S/scripts/studio.py"

python "$studio" new last output/my-story
python "$studio" preview output/my-story --at 18.4 24 27.4 34 --out output/board.png
python "$studio" render output/my-story --start 26 --duration 2 --draft --out output/test.mp4
python "$studio" render output/my-story --out output/final.mp4
python "$studio" check output/final.mp4
```

打开 output/my-story/film.py 的 leads() 改动作，修改 music.py 的触发时间同步音效。文件名已存在时工具会停止，迭代时换一个输出名。只运行可信的场景代码。查看[渲染接口与参数](skills/stick-story-studio/references/production.md)。

## 贡献与授权

提交新模板时附带 scene.json、film.py、关键动作秒数和素材来源。将模板加入 tests/smoke.py 后运行 `python tests/smoke.py`。请勿提交临时渲染目录、未授权素材或个人配置。

代码、文档和六套模板采用 [MIT](LICENSE)。media/ 下的预览及 Release 中的示例影片供观看、下载和学习，未附带单独的转载或商用授权。相关名称及商标归各自权利人所有。本项目与片中提及的模型厂商无隶属关系。
