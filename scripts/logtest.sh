#!/bin/bash

#===============================================
# 日志测试系统 - 一键启动管理脚本
#===============================================

APP_NAME="LogTestSystem"
APP_DIR="/root/SOCLogs"
MAIN_SCRIPT="main.py"
PID_FILE="/tmp/logtestsystem.pid"
LOG_FILE="/tmp/logtestsystem.log"
PORT=8080

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 获取PID
get_pid() {
    if [ -f "$PID_FILE" ]; then
        cat "$PID_FILE"
    else
        ps aux | grep -E "python.*$MAIN_SCRIPT" | grep -v grep | awk '{print $2}' | head -1
    fi
}

# 检查进程是否运行
is_running() {
    local pid=$(get_pid)
    if [ -n "$pid" ] && ps -p "$pid" > /dev/null 2>&1; then
        return 0
    else
        return 1
    fi
}

# 启动服务
start() {
    if is_running; then
        local pid=$(get_pid)
        echo -e "${YELLOW}服务已在运行中 (PID: $pid)${NC}"
        return 1
    fi

    echo -e "${BLUE}正在启动 $APP_NAME...${NC}"

    cd "$APP_DIR"

    if [ ! -d "venv" ]; then
        echo -e "${YELLOW}虚拟环境不存在，正在创建...${NC}"
        python3 -m venv venv
    fi

    source venv/bin/activate

    nohup python "$MAIN_SCRIPT" > "$LOG_FILE" 2>&1 &
    local pid=$!

    echo $pid > "$PID_FILE"

    sleep 3

    if is_running; then
        echo -e "${GREEN}✓ 服务启动成功 (PID: $pid)${NC}"
        echo -e "${BLUE}Web界面: http://localhost:$PORT${NC}"
        echo -e "${BLUE}API文档: http://localhost:$PORT/docs${NC}"
    else
        echo -e "${RED}✗ 服务启动失败${NC}"
        echo -e "${YELLOW}请查看日志: tail -f $LOG_FILE${NC}"
        return 1
    fi
}

# 停止服务
stop() {
    if ! is_running; then
        echo -e "${YELLOW}服务未运行${NC}"
        return 1
    fi

    local pid=$(get_pid)
    echo -e "${BLUE}正在停止服务 (PID: $pid)...${NC}"

    kill "$pid" 2>/dev/null

    local count=0
    while is_running && [ $count -lt 10 ]; do
        sleep 0.5
        count=$((count + 1))
    done

    if is_running; then
        echo -e "${YELLOW}强制终止中...${NC}"
        kill -9 "$pid" 2>/dev/null
        sleep 1
    fi

    if ! is_running; then
        rm -f "$PID_FILE"
        echo -e "${GREEN}✓ 服务已停止${NC}"
    else
        echo -e "${RED}✗ 服务停止失败${NC}"
        return 1
    fi
}

# 重启服务
restart() {
    echo -e "${BLUE}正在重启服务...${NC}"
    stop
    sleep 2
    start
}

# 查看状态
status() {
    if is_running; then
        local pid=$(get_pid)
        echo -e "${GREEN}● $APP_NAME 运行中 (PID: $pid)${NC}"
        echo -e "${BLUE}Web界面: http://localhost:$PORT${NC}"
        echo -e "${BLUE}API文档: http://localhost:$PORT/docs${NC}"

        if command -v curl &> /dev/null; then
            if curl -s "http://localhost:$PORT/" > /dev/null 2>&1; then
                echo -e "${GREEN}✓ 服务响应正常${NC}"
            else
                echo -e "${YELLOW}⚠ 服务可能未正常响应${NC}"
            fi
        fi
    else
        echo -e "${RED}● $APP_NAME 未运行${NC}"
    fi
}

# 查看日志
logs() {
    if [ -f "$LOG_FILE" ]; then
        tail -f "$LOG_FILE"
    else
        echo -e "${YELLOW}日志文件不存在${NC}"
    fi
}

# 查看错误日志
error_logs() {
    if [ -f "$LOG_FILE" ]; then
        grep -i "error\|exception\|traceback" "$LOG_FILE" | tail -50
    else
        echo -e "${YELLOW}日志文件不存在${NC}"
    fi
}

# 健康检查
health() {
    echo -e "${BLUE}正在进行健康检查...${NC}"

    local checks=0
    local passed=0

    # 检查进程
    ((checks++))
    if is_running; then
        echo -e "${GREEN}✓ 进程运行正常${NC}"
        ((passed++))
    else
        echo -e "${RED}✗ 进程未运行${NC}"
    fi

    # 检查端口
    ((checks++))
    if netstat -tuln 2>/dev/null | grep -q ":$PORT " || ss -tuln 2>/dev/null | grep -q ":$PORT "; then
        echo -e "${GREEN}✓ 端口 $PORT 监听正常${NC}"
        ((passed++))
    else
        echo -e "${RED}✗ 端口 $PORT 未监听${NC}"
    fi

    # 检查HTTP响应
    ((checks++))
    if command -v curl &> /dev/null; then
        if curl -s -o /dev/null -w "%{http_code}" "http://localhost:$PORT/" | grep -q "200\|404"; then
            echo -e "${GREEN}✓ HTTP服务响应正常${NC}"
            ((passed++))
        else
            echo -e "${RED}✗ HTTP服务无响应${NC}"
        fi
    else
        echo -e "${YELLOW}⚠ curl未安装，跳过HTTP检查${NC}"
        ((passed++))
    fi

    echo -e "${BLUE}检查结果: $passed/$checks 通过${NC}"
}

# 清理
clean() {
    stop
    rm -f "$PID_FILE" "$LOG_FILE"
    echo -e "${GREEN}✓ 清理完成${NC}"
}

# 帮助信息
show_help() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}  日志测试系统 - 管理脚本${NC}"
    echo -e "${BLUE}========================================${NC}"
    echo
    echo -e "${GREEN}用法:${NC} $0 <命令>"
    echo
    echo -e "${YELLOW}可用命令:${NC}"
    echo -e "  ${GREEN}start${NC}     - 启动服务"
    echo -e "  ${GREEN}stop${NC}      - 停止服务"
    echo -e "  ${GREEN}restart${NC}   - 重启服务"
    echo -e "  ${GREEN}status${NC}    - 查看服务状态"
    echo -e "  ${GREEN}logs${NC}      - 查看服务日志"
    echo -e "  ${GREEN}error${NC}     - 查看错误日志"
    echo -e "  ${GREEN}health${NC}    - 健康检查"
    echo -e "  ${GREEN}clean${NC}     - 清理进程和日志"
    echo -e "  ${GREEN}help${NC}      - 显示帮助信息"
    echo
    echo -e "${YELLOW}示例:${NC}"
    echo -e "  $0 start"
    echo -e "  $0 status"
    echo -e "  $0 restart"
    echo
}

# 主程序
case "$1" in
    start)
        start
        ;;
    stop)
        stop
        ;;
    restart)
        restart
        ;;
    status)
        status
        ;;
    logs)
        logs
        ;;
    error)
        error_logs
        ;;
    health)
        health
        ;;
    clean)
        clean
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo -e "${RED}未知命令: $1${NC}"
        echo
        show_help
        exit 1
        ;;
esac

exit 0