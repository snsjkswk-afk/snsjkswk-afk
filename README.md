<img width="100%" src="./assets/star-lake.svg" alt="Sigurd 的星湖夜景，远处是群山和环形行星" />

# 你好，我是 Sigurd

我做 **AI 数据应用**和**浏览器里的实时 3D 交互**。最近，我在改进电商问数助手的断线处理，也在做支持玩家中途加入的多人联机游戏。

## [电商问数 · 自然语言数据分析助手](https://github.com/snsjkswk-afk/shopkeeper-agent)

> 2025 年第一季度，华东地区销售额最高的 5 个商品是哪些？

用户在页面上提问，系统检索商品、地区和销售额相关的字段与指标，生成并执行 SQL。页面随查询进度更新，最后用表格展示结果。

我基于 [上游项目 didilili/shopkeeper-agent](https://github.com/didilili/shopkeeper-agent) 做了二次开发，主要改动集中在**模型接入和问数体验**。

- **接入百炼千问**，优化问数首页。点击销售、商品或会员分析示例即可填入问题，修改后再提交。
- **修复流式响应解析**，兼容两种换行格式，避免把查询进度和最终结果误读成同一条消息。
- **处理查询中断**，已收到的结果会保留。连接提前结束且没有结果时，用户可以编辑原问题后重试。

`Python` · `LangGraph` · `FastAPI` · `MySQL` · `React` · `TypeScript` · `SSE`

[查看项目源码](https://github.com/snsjkswk-afk/shopkeeper-agent) · [我的改动](https://github.com/snsjkswk-afk/shopkeeper-agent#我的改动) · [本地运行](https://github.com/snsjkswk-afk/shopkeeper-agent#首次运行)

## 公开作品

| 项目 | 可以看到什么 | 从这里开始 |
| --- | --- | --- |
| [霓虹前线](https://github.com/snsjkswk-afk/neon-front) | 8v8 浏览器联机游戏。Three.js 渲染场景，Node.js 服务端推进对局，支持 AI 补位、玩家接替和断线重连。 | [对局逻辑](https://github.com/snsjkswk-afk/neon-front/blob/main/server/match.ts) · [测试记录](https://github.com/snsjkswk-afk/neon-front/blob/main/TESTS.md) |
| [实时 3D 作品集](https://github.com/snsjkswk-afk/ai-webgl-gallery) | 用 WebGL 2、Three.js 和 WebGPU 实现雨夜赛车、星湖、水岸漫游与果冻材质实验。 | [作品预览与运行方法](https://github.com/snsjkswk-afk/ai-webgl-gallery#readme) |
| 学生信息管理系统 | Spring Boot、MyBatis 和 MySQL 处理鉴权、分页查询与操作日志，Vue 3 和 ECharts 展示班级、学生与统计数据。 | [后端接口](https://github.com/snsjkswk-afk/java-web-ai-test-back#readme) · [前端页面](https://github.com/snsjkswk-afk/java-web-ai-test-fronttt#readme) |

<details open>
<summary>查看贡献动画</summary>

<img width="100%" src="./assets/snake.svg" alt="像素蛇沿 GitHub 贡献格移动" />

</details>
