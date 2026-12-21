<!-- part: 02-building-the-room | sections: 2 -->

# 2 搭出那个房间（Building the room）

说说这个房间吧，这大概是我把 Claude 逼得最狠的地方。LLM 工具最美妙的一点，就是让我做成了以前根本做不了的事——Blender 怎么用，我一窍不通。我只管描述想要什么，Claude 用代码写出几何体，渲染一张静帧，我再提意见。

现在这个房间是大约 3,000 行 Python 代码，把 Blender 当成库来操控。其中几个脚本是：

- `tape_model.py`（332 行）：一盘 VHS 录像带，187 × 103 × 25 毫米，做成空心外壳，里面有带盘、磁带、导柱，还有一扇带铰链的防尘门。
- `gear90s.py`（659 行）：一张 90 年代记者的书桌。电话连着微型磁带答录机，垫在一本电话簿上；还有 Rolodex 名片架、软盘、寻呼机、太阳能计算器、Discman 和 Walkman，电线从桌子后面一路拖到墙上的插座。
- `retro_pc.py`（431 行）：一台 80 年代末的米色 PC 兼容机，牌子是编的，配两个 5.25 英寸软驱、一把钥匙锁、一个红色拨杆开关，14 英寸绿屏显像管显示器架在能俯仰、能旋转的底座上，外加一把 XT 风格的键盘。
- `room_back.py`（290 行）：镜头背后的那半间房，只有在反光里和自由环视时才看得到：一扇四格镶板门，锁孔里插着钥匙，门缝底下透着光；一个胶木（Bakelite）电灯开关、一圈灰泥檐口线，还有一座瓷砖暖炉。

什么时候上网淘可以自由使用的模型，什么时候自己从头建道具，都是 Claude 自己拿主意。有些家具来自 Poly Haven（CC0 许可），但大多数东西都是“Claude 制造”——书桌、电视和录像机、Discman、Walkman、整台老电脑，还有整个房间的几何结构。连表面纹理也是代码：Claude 做的木头、灰泥、塑料和金属，全是程序化噪声（procedural noise），不是照片。

![Figure 7](../figures/fig-07.jpg)

*Figure 7. The home view in Blender.*

*图 7. Blender 里的主页视角（还没上材质的素模）。*

我一直催着要照片级的真实感，没多久我们就聊到了光照贴图（light map）。我想要的那种柔和的反弹光，浏览器里的实时光照做不出来，于是 Claude 决定用 Blender 的路径追踪器 Cycles，把光“烘焙”（bake）进纹理里。这个过程繁琐得出人意料：每个静态表面都要有第二套 UV，打包进图集（atlas）；每张图集最多配四张贴图：不带光的本色、房间自身灯具的光（台灯、城市辉光、月光）、电视单独发出的光（按纯白发光来算），以及关掉台灯后的房间。着色器（shader）会按录像带正在放的画面给电视光染色，所以放一盘蓝色的带子，整个房间就跟着变蓝：

```glsl
vec3 lamps = pow(texture2D(irrA, uv).rgb, vec3(3.0)) * sA;  // desk lamp, city, moon
vec3 tv    = pow(texture2D(irrB, uv).rgb, vec3(3.0)) * sB;  // the TV alone, baked white
vec3 light = lamps + tv * tvColor;
```

会动的东西（录像带、旋钮、录像机的仓门、LED、各块屏幕）不烘焙，都是实时打光。

![Figure 8](../figures/fig-08.jpg)

*Figure 8. The home view path-traced in Cycles with the TV off: All visible light here is pre-rendered.*

*图 8. 用 Cycles 做路径追踪渲染的主页视角，电视关着：你看到的所有光都是预先渲染好的。*

![Figure 9](../figures/fig-09.jpg)

*Figure 9. Three of the texture atlases, each as color and three light maps: the lamps, the TV alone, and the desk lamp off.*

*图 9. 其中三张纹理图集（自上而下：小物件、书桌、房间），每张都分成本色和三张光照贴图：灯光、只有电视光、关掉台灯。*

我不想在这儿替 Claude 吹得太过——可这一切光靠代码就能做出来，我是真觉得离谱。

顺带说一句，我骑着车到处晃、Claude 在云端干活，这固然很酷，但重度 3D 工作有专用 GPU 确实会舒服很多。在任何线程里点一下那个小小的 “+” 图标，选 `Work Locally`，就能把你自己的电脑接进来，让 Claude 用它加速渲染。

## 窗外的景色（The view outside）

“窗外”该是什么样，我心里很有数：要像照片一样真，要有生气，又不能吃掉访客机器太多 CPU/GPU。你大概也猜到了，这一次我照样不需要事先知道哪种做法最好，我们干脆把每种方案都做了一遍。

最早的占位图是一张照片（Billie Grace Ward 拍的 “Berlin Skyline”，CC BY 2.0 许可）。我自作聪明，想着干脆用 Blender 生成一整条天际线。效果挺不错，只是到底没照片好看，于是我放弃了这个方向。

![Figure 10](../figures/fig-10.jpg)

*Figure 10. The window directions: the photo that shipped, a street drawn in code, rooftops generated from a seed, and a Blender street baked like the room, with its video store and lounge up close.*

*图 10. 窗景的几个方向：最终上线的照片、用代码画的街道、由随机种子（seed）生成的屋顶，以及和房间一样烘焙出来的 Blender 街道，附街上录像店和酒廊的近景。*

Claude 有个更好的主意：我们用了开源的深度估计模型 [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2)，把照片变成一张 50 KB 的深度图，分两个通道：一个柔和，镜头微微飘动时，桅杆、信号灯和近处的楼会在天际线前错开滑动；一个锐利，让火车能从楼房后面钻过去、藏起来。

这下两头的好处都占了：看到的是真照片，又有了深度，可以加上会动的灯光和火车。它们全由 GPU 直接画在照片上面，几乎不费 CPU：

![Figure 11](../figures/fig-11.jpg)

*Figure 11. The photo and the two depth maps: soft for parallax, sharp to hide trains*

*图 11. 原照片和两张深度图：柔和的用来做视差（parallax），锐利的用来遮住火车*
