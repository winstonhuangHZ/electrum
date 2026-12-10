# Electrum · Desktop UI experiment

这是基于 [Electrum](https://github.com/spesmilo/electrum) 的个人桌面界面实验分支，目标是让 Qt 钱包在 macOS 上更易读、更一致，同时保留上游钱包功能。它不是 Electrum 官方发行版，也没有获得上游项目的背书。

> **状态：实验性预览，不建议用于真实资金。** 钱包加载、恢复、硬件钱包以及联网交易的完整流程尚未全部验证。请勿把成功构建或界面测试理解为安全审计结论。

上游 Electrum 的原始说明保留在 [README.upstream.md](README.upstream.md)；其中的下载和贡献指南针对上游项目。本分支的详细进度及限制见 [UI_MODERNIZATION_STATUS.md](UI_MODERNIZATION_STATUS.md)。

## 本分支包含什么

- 重新组织的侧边导航，以及使用现有钱包状态和交易历史模型的 Overview。
- 调整后的发送、接收、设置和钱包创建向导布局；交易确认界面会在交易估算不可用时清除旧手续费信息。
- 中性色的浅色／深色界面，深色模式使用暖金强调；macOS 的手动深色选项使用原生外观。部分既有控件和高级弹窗仍需逐项验证实时主题切换。
- 更新的线性操作与状态图标；Coins 图标采用 [Lucide](https://lucide.dev/icons/coins) 设计，其 ISC 许可随源码和安装包提供。

改动主要集中在 `electrum/gui/qt/`，另包含 macOS 打包配置和测试。当前分支没有改动上游的密码学、密钥管理、钱包核心或交易签名模块；但发送和确认界面参与展示和操作交易，仍必须单独验证。

## 当前验证范围

- 使用隔离的数据目录和离线测试网钱包，实际检查过主要页面、浅色和深色外观、窄窗口、收款请求，以及地址和金额输入。
- 界面回归测试覆盖导航、总览、状态图标、主题和部分交易确认显示；上游的交易构造及离线签名测试各运行过一个测试用例。
- **尚未完成：**使用此打包版本完成联网测试网转账和广播、完整钱包恢复、硬件钱包及全部高级流程验证。Apple Silicon 安装包未在对应硬件上运行验证。
- 本分支的 macOS 构建使用 Qt 6.12.1，最低目标为 macOS 14；旧 Qt 版本的 macOS 无障碍桥接问题及兼容性权衡见进度文档。

## 预览构建

[Personal macOS build](https://github.com/winstonhuangHZ/electrum/actions/workflows/personal-macos.yml) 在分支推送后构建 Intel 和 Apple Silicon 的 DMG，并在对应 Actions 运行页面提供产物。产物是**未签名、未公证的实验构建**，不是上游 Electrum 签名发行版；Actions 产物保留 14 天。下载时请核对运行记录中的提交 SHA，避免把旧包当成当前代码。

上次确认成功的构建是 [`343d81cd4`](https://github.com/winstonhuangHZ/electrum/actions/runs/48290426846)：两个 DMG 的镜像校验通过，Intel 包的命令行启动检查通过。此记录不代表之后的提交也已构建成功。

## 从源码进行隔离测试

先按上游 [macOS 开发指南](contrib/osx/README_macos.md) 安装依赖；该文档的克隆地址指向上游，使用本分支时请改为：

```sh
git clone --branch personal/ui-modernization https://github.com/winstonhuangHZ/electrum.git
cd electrum
git submodule update --init
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e '.[gui,crypto]'
```

使用独立的临时数据目录、测试网和离线模式启动 GUI：

```sh
test_data="$(mktemp -d "${TMPDIR:-/tmp}/electrum-ui.XXXXXX")"
./run_electrum --testnet --offline -D "$test_data" gui
```

`test_data` 是临时目录；如需重复使用测试钱包，应记录并妥善保存该目录。请勿在该测试环境导入真实钱包文件、助记词或私钥。

运行本分支的相关界面回归测试：

```sh
python3 -m unittest \
  tests.test_macos_appearance tests.test_payto_theme tests.test_modern_icons \
  tests.test_wallet_navigation tests.test_wallet_overview tests.test_tx_editor_ui
```

这些测试需要已安装的 Qt 和 Electrum 依赖，不等同于完整测试套件或真实交易验收。完整的上游测试及平台构建说明见 [README.upstream.md](README.upstream.md)。

## 审查改动

本分支的初始上游基线是 `ae0f4fc1721a251b887abd0915628c24e371afd6`。在本地查看从该基线到当前 HEAD 的完整改动：

```sh
git diff --stat ae0f4fc1721a251b887abd0915628c24e371afd6 HEAD
git diff ae0f4fc1721a251b887abd0915628c24e371afd6 HEAD
```

如需可应用的完整补丁（包括二进制参考图），使用 `git diff --binary <baseline> HEAD`。GitHub 上也可[比较基线与个人分支](https://github.com/winstonhuangHZ/electrum/compare/ae0f4fc1721a251b887abd0915628c24e371afd6...personal/ui-modernization)；分支继续更新时，该比较页面会随之变化。

## 许可与致谢

Electrum 上游项目采用 [MIT 许可](LICENCE)，原作者与贡献者见 [AUTHORS](AUTHORS)。Lucide Coins 图标的许可见 [lucide-isc-license.txt](electrum/gui/icons/lucide-isc-license.txt)。


## 支持项目

如果这个非官方界面实验对您有帮助，欢迎自愿支持我的工作；这笔打赏不代表支持 Electrum 上游项目。

![Bitcoin 打赏二维码](assets/bitcoin-support.png)

Bitcoin 地址：`bc1qefmn3yq5gyyjq38yxhln34adcv46wmsx4ervvs`

[使用 Bitcoin 钱包打赏](bitcoin:bc1qefmn3yq5gyyjq38yxhln34adcv46wmsx4ervvs)

### Lightning 打赏

Lightning 地址：`differentash6562@cake.cash`

![Lightning 打赏二维码](assets/lightning-support.png)

[使用 Lightning 钱包打赏](lightning:lnurl1dp68gurn8ghj7cmpddjjucmpwd5z7tnhv4kxctttdehhwm30d3h82unvwqhkg6txvejhyetww3shx6pkx5mrysx58r5)
