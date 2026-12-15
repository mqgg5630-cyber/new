# 《归途，六点二十》最终合并版提示词（Muse 用）

竖版 9:16，6 段 × 10 秒，约 60 秒。合并了两版改写的优点：
- 取自「连续性版」：每段只做一个动作弧线；明确写出开场姿态、动作、末态；绝大多数镜头固定机位、人物大小不变，降低崩坏率。
- 取自「帧链版」：同一地点的段落用上一段最后一帧当首帧，接缝几乎无感；S04 楼梯改为侧面机位（背后机位已实测失败）；每段最后 1.5 秒定格、清晰，方便取帧。

## 用法（按顺序）

1. 一段一段按顺序生成。哪段崩了，只重做那段和之后依赖它的段。
2. 首帧规则：
   - S01：上传原首帧图。
   - S02、S03、S04：换了场景，**不要**用上一段末帧当首帧（背景会穿帮）。生成器支持参考图就上传 S01 原图作角色参考，否则直接粘贴文字。
   - S05、S06：同一地点，上传**上一段生成视频的最后一帧**作首帧。
3. 剪辑：
   - S01→S02→S03→S04：换场景处直接硬切，选姿态稳定的一帧切，靠「同姿态、同朝向、同人物大小」做动作匹配剪辑。亮度差可加 4–8 帧短叠化，不要用长叠化掩盖姿态跳变。
   - S04→S05→S06：帧链段，剪掉后一段开头 2 帧，直接首尾相接。
4. 每段生成后检查：马尾在右耳后、红发带和胸前蝴蝶结都在、毛衣开衫没有口袋、人物大小和朝向与上一段末态一致。

## 接点一览

| 接点 | 方式 | 匹配内容 |
| --- | --- | --- |
| S01→S02 | 硬切 | 后侧身回望，看向画面右侧 |
| S02→S03 | 硬切 | 右向侧身，迈步中 |
| S03→S04 | 硬切 | 右向侧身，抬眼向上 |
| S04→S05 | 帧链 | 前臂搭栏杆，低头看铁轨 |
| S05→S06 | 帧链 | 栏杆边侧脸，闭眼 |

说明：这是可测试的文本方案，尚未在 Muse 上实测。

---

## S01 · 校门：慢步后回望

【首帧】上传原首帧图（钉脸参考图）。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: the school gate.
OPENING STATE: full-body rear three-quarter view, Hinata centered on the path, both hands loosely clasped behind her back, beginning a slow step away from camera.
ACTION ARC: two measured steps forward, she stops, then turns only her head about 25 degrees over her right shoulder; torso and feet stay put, expression quiet and neutral.
END STATE (8.5-10s, hold still, sharp, no motion blur): centered rear three-quarter body, head turned over her right shoulder, eyes toward frame-right, hands behind her back, ponytail settling toward frame-right.
Camera: locked tripod, eye-level, full-body/medium-long framing, same subject size throughout, no push-in, no pan.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【衔接到 S02】换场景，硬切。S02 不用末帧当首帧（背景不同会穿帮），靠同一姿态、朝向、人物大小做动作匹配剪辑。

---

## S02 · 商店街：接回望 → 侧身向右走

【首帧】可选：上传 S01 原首帧图只作角色参考（不是首帧）。没有参考图功能就直接粘贴文字。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: the same narrow shopping street, closed metal shutters, one softly glowing vending machine at frame-right.
OPENING STATE: match the previous shot exactly in body angle and scale: rear three-quarter view, Hinata centered, hands clasped behind her back, head turned over her right shoulder toward frame-right.
ACTION ARC: one slow shoulder turn into a right-facing side profile, then two unhurried steps toward frame-right; her eyes lift from the pavement to just above the horizon. She never walks toward camera.
END STATE (8.5-10s, hold, sharp): full-body side profile facing frame-right, one foot just planted, gaze slightly raised, hands behind her back, ponytail settling.
Camera: locked tripod, full-body/medium-long framing, same subject size and screen position, no tracking, no pan, no push-in. Vending machine glows steadily, never flashes.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【衔接到 S03】换场景，硬切，动作匹配：同一右向侧身、同一步态。

---

## S03 · 高架桥下：走到光束边 → 抬眼停住

【首帧】可选：角色参考图同 S02。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: beneath the elevated railway, concrete pillars, a worn crosswalk, one warm shaft of sunset light.
OPENING STATE: full-body right-facing side profile, same body size, frame-center, mid-step, gaze slightly raised, moving toward frame-right.
ACTION ARC: three slow, even steps from center toward the right third; she stops at the edge of the light shaft and lifts only her eyes and chin a few degrees toward the overhead girders. Body keeps facing frame-right. A soft train shadow may sweep the background but never covers her.
END STATE (8.5-10s, hold, sharp): full-body side profile facing frame-right near the right third, chin gently raised, eyes on the girders, one foot planted.
Camera: locked tripod, eye-level, full-body/medium-long framing, no pan, tilt, zoom or tracking. Exposure readable, never black her out.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【衔接到 S04】换场景，硬切，动作匹配：同一右向侧身、同一抬眼方向。

---

## S04 · 天桥楼梯（侧面机位）：上楼 → 顶端前臂落栏

【首帧】可选：角色参考图同 S02。背后机位上楼已经失败过，这里固定用侧面。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: the stairs of the pedestrian bridge, plain steel handrail.
OPENING STATE: pure side view, full body, Hinata at the foot of the stairs facing frame-right, chin slightly raised, right hand resting lightly on the handrail.
ACTION ARC: she climbs four slow, evenly spaced steps at the same pace, hand sliding along the rail, reaches the top landing and lets her right forearm settle on the top rail, then lowers her gaze toward the tracks below.
END STATE (8.5-10s, hold, sharp): full-body side view on the landing facing frame-right, right forearm on the rail, shoulders relaxed, head angled down toward the railway.
Camera: pure side view, the camera only pans and rises gently alongside the staircase to keep her full body in frame at the same size; no orbit, no angle change, no push-in. Gentle golden rim light, soft violet stair shadows.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【衔接到 S05】同一地点：S05 上传 S04 最后一帧作为首帧（帧链）。拼接时剪掉 S05 开头 2 帧。

---

## S05 · 天桥栏杆：低头 → 目光随列车望向远方

【首帧】上传 S04 生成视频的最后一帧。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: the same footbridge above the railway, same rail.
OPENING STATE: identical to the first frame image: full-body side view, right forearm on the top rail, shoulders relaxed, eyes lowered toward the tracks. Do not jump, re-pose or re-frame at the first frame.
ACTION ARC: one silver train with a muted red stripe passes below and behind her from frame-left to frame-right; her eyes follow it, then rise to the far horizon after it leaves. Head and torso make only a small natural adjustment; she never leaves the rail.
END STATE (8.5-10s, hold, sharp): same rail, same side profile and body size, gaze on the horizon, eyelids gently closed, mouth neutral.
Camera: locked tripod, full-body/medium-long framing, no push-in, no pan. The train stays in the background; its shadow never hides her face.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【衔接到 S06】同一地点：S06 上传 S05 最后一帧作为首帧。剪掉 S06 开头 2 帧。

---

## S06 · 天桥近景：睁眼 → 看向镜头浅笑（结尾）

【首帧】上传 S05 生成视频的最后一帧。

```text
HINATA, the same 17-year-old Japanese schoolgirl in every frame (do not redesign): slim, 7.2-head proportion; long straight honey-blonde hair below the shoulder blades, straight fringe, two thin cheek locks, one HIGH ponytail tied behind her right ear with one large dark-red ribbon bow, tail falling on her right shoulder; crimson-red half-lidded eyes, thin straight light-brown brows, small nose, calm level mouth, almost no blush. Fixed wardrobe: plain beige knit cardigan with three cream buttons, ribbed hem, flat knit front with absolutely no pockets; navy sailor collar with two thin white stripes; one large dark-red chest bow; navy tartan pleated skirt; black knee socks; dark-brown loafers. Ribbon and chest bow always visible; no extra accessories or bows.
Visual style: polished hand-drawn anime film still, clean linework, restrained cel shading, warm amber sunset against cool violet shadows, soft evening air, 18:20. Tall vertical 9:16 canvas, same for all segments. One continuous 10-second shot, no internal cut, no fade.
Location: the same footbridge, same rail, same sunset.
OPENING STATE: identical to the first frame image: side profile, right forearm on the rail, eyes closed, mouth level. No jump at the first frame.
ACTION ARC: she opens her eyes, her pupils move toward the lens first, then she slowly turns her head about 20 degrees toward camera. After she stops, the corners of her closed mouth lift into one very small, gentle smile. No teeth, no blush, no second expression change.
END STATE (8.5-10s, hold for a clean ending): head gently turned toward the lens, calm eyes, small closed-mouth smile, only a few hair strands moving in the breeze.
Camera: 0-2.5s a very slow, smooth push-in from medium-long to waist-up medium shot, then completely static to the end; no orbit, no zoom jump.
Avoid: character redesign, chibi, ponytail on the wrong side, low ponytail, twin tails, bun, missing ribbon, extra bow or accessories, pockets or pocket flaps, big smile, teeth, heavy blush, extra people, readable text, signs, logos, watermark, lens flare, flicker, sudden exposure or colour change, fast motion, slow motion, camera shake, zoom jump.
```

【结尾】最后 1 秒定格即可，不加淡出。

