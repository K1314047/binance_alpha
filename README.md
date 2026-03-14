## 一、项目目标

实现一个长期运行的监控脚本，定时从数据源抓取币安 Alpha 空投信息，并在以下场景推送到 Telegram：

1. 发现新的 Alpha 空投项目时推送
2. 项目信息补充了积分门槛时推送
3. 每天早上推送“今日预告”
4. 在活动开始前 20 分钟发送提醒

------

## 二、项目原理

脚本的核心逻辑很简单：

- 周期性请求接口：
  `https://alpha123.uk/api/data?fresh=1`
- 读取返回的 `airdrops` 数据
- 与上一轮缓存做对比
- 如果发现新增项目或状态变化，就发送 Telegram 消息
- 使用 APScheduler 定时执行轮询和提醒任务

------

## 三、准备环境

### 1. 服务器要求

建议使用 Linux 服务器，例如 Ubuntu / Debian。

需要安装：

- Python 3
- pip
- 虚拟环境 venv

### 2. 安装 Python 环境

```
apt update
apt install -y python3 python3-venv python3-pip
```

------

## 四、创建项目目录

```
mkdir -p ~/binance_alpha
cd ~/binance_alpha
```

创建虚拟环境并激活：

```
python3 -m venv venv
source venv/bin/activate
```

------

## 五、安装依赖

在项目目录中新建 `requirements.txt`：

```
requests
apscheduler
```

安装依赖：

```
pip install -r requirements.txt
```

------

## 
