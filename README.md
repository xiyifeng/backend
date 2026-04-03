# Backend API

带 MySQL 数据库的 Python 后端项目，使用 FastAPI 框架。

## 技术栈

- FastAPI - Web 框架
- SQLAlchemy - ORM
- MySQL - 数据库
- JWT - 用户认证

## 快速启动

```bash
cd backend

# 复制环境配置
cp .env.example .env
# 编辑 .env 填入数据库连接信息

# 安装依赖
pip install -r requirements.txt

# 启动 MySQL（如未运行）
sudo mkdir -p /var/run/mysqld && sudo chown mysql:mysql /var/run/mysqld && sudo service mysql start

# 启动服务
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## API 文档

启动服务后访问 http://localhost:8000/docs

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /auth/register | 用户注册 |
| POST | /auth/login | 登录获取 Token |
| GET | /users | 获取用户列表 |
| GET | /users/{id} | 获取单个用户 |
| PUT | /users/{id} | 更新用户 |
| DELETE | /users/{id} | 删除用户 |
