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
## 六、运行测试

在项目目录中运行：

```
python main.py
```

如果正常，会看到类似输出：

```
✅ 获取空投数据成功
✅ 空投监测系统已启动（Telegram 推送版）
✅ Alpha 空投监控已启动
✅ Telegram 推送成功
```

同时 Telegram 也会收到一条启动提示消息。

停止运行按：

```
Ctrl + C
```

停止时会收到：

```
⏹ Alpha 空投监控已停止
```

------

## 七、后台运行

如果希望脚本退出终端后仍然继续运行，可以使用 `nohup`。

### 启动后台运行

```
nohup python main.py > run.log 2>&1 &
```

命令解释：

- `nohup`：让程序不受终端关闭影响
- `> run.log`：把输出写入日志文件
- `2>&1`：把错误输出也写入日志
- `&`：放到后台执行

启动后，终端可能显示：

```
[1] 32452
```

其中 `32452` 是进程号。

------

### 查看日志

```
tail -f run.log
```

如果看到类似输出，说明程序在正常工作：

```
✅ 获取空投数据成功
✅ 空投监测系统已启动（Telegram 推送版）
✅ Telegram 推送成功
```

------

### 查看进程是否还在运行

```
ps -ef | grep "python main.py"
```

或者：

```
ps -p 32452 -o pid,cmd
```

如果还能看到 `python main.py`，就说明后台任务仍在运行。

------

### 停止后台运行

正常停止：

```
kill 32452
```

强制停止：

```
kill -9 32452
```

------

## 
## 
