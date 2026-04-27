# 传统手工艺品销售系统

一个基于 Django 框架开发的传统手工艺品销售电商系统，采用 Django 全栈框架快速搭建，前端内置模板引擎渲染页面，SQLite 存储商品与订单数据。

## 功能特性

### 核心功能
- **手工艺品上架展示**：商品分类展示、商品详情页、搜索与筛选
- **购物车结算**：添加/删除商品、修改数量、价格计算
- **订单状态跟踪**：订单创建、支付状态、发货状态、收货确认
- **卖家后台管理**：商品管理、订单管理、用户管理（基于 Django Admin）

### 用户功能
- 用户注册/登录/登出
- 个人资料管理
- 订单历史查询
- 购物车管理

### 卖家功能
- 商品上架/下架
- 库存管理
- 订单状态管理
- 后台数据统计

## 技术栈

- **后端框架**：Django 4.2+
- **前端模板**：Django Template Engine + Bootstrap 5
- **数据库**：SQLite3
- **图片处理**：Pillow

## 项目结构

```
shougongxiaoshou/
├── manage.py                 # Django 管理脚本
├── requirements.txt          # 项目依赖
├── shougongxiaoshou/        # 项目配置目录
│   ├── __init__.py
│   ├── settings.py          # 项目设置
│   ├── urls.py              # 主路由配置
│   ├── wsgi.py              # WSGI 配置
│   └── asgi.py              # ASGI 配置
├── products/                 # 商品应用
│   ├── models.py            # 商品数据模型
│   ├── views.py             # 商品视图
│   ├── urls.py              # 商品路由
│   └── admin.py             # 商品后台管理
├── cart/                     # 购物车应用
│   ├── cart.py              # 购物车核心逻辑
│   ├── views.py             # 购物车视图
│   ├── urls.py              # 购物车路由
│   ├── forms.py             # 购物车表单
│   └── context_processors.py # 上下文处理器
├── orders/                   # 订单应用
│   ├── models.py            # 订单数据模型
│   ├── views.py             # 订单视图
│   ├── urls.py              # 订单路由
│   ├── forms.py             # 订单表单
│   └── admin.py             # 订单后台管理
├── users/                    # 用户应用
│   ├── models.py            # 用户资料模型
│   ├── views.py             # 用户视图
│   ├── urls.py              # 用户路由
│   ├── forms.py             # 用户表单
│   ├── admin.py             # 用户后台管理
│   └── signals.py           # 信号处理
├── templates/                # 模板目录
│   ├── base.html            # 基础模板
│   ├── products/            # 商品模板
│   ├── cart/                # 购物车模板
│   ├── orders/              # 订单模板
│   └── users/               # 用户模板
├── static/                   # 静态文件目录
└── media/                    # 媒体文件目录
```

## 安装与运行

### 环境要求
- Python 3.9+
- Django 4.2+
- Pillow 9.0+

### 安装步骤

1. **克隆项目**
```bash
cd e:\projects\shougongxiaoshou
```

2. **创建虚拟环境（可选但推荐）**
```bash
python -m venv venv
# Windows 激活虚拟环境
venv\Scripts\activate
```

3. **安装依赖**
```bash
pip install -r requirements.txt
# 或者使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

4. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **创建超级管理员（卖家后台）**
```bash
python manage.py createsuperuser
```

6. **运行开发服务器**
```bash
python manage.py runserver
```

7. **访问系统**
- 前台首页：http://127.0.0.1:8000/
- 管理后台：http://127.0.0.1:8000/admin/

## 数据模型说明

### 商品模块
- **Category（分类）**：商品分类管理
- **Product（商品）**：商品信息，包含名称、价格、库存、图片等

### 购物车模块
- **Cart（购物车）**：基于 Session 实现的购物车，支持添加、删除、修改数量

### 订单模块
- **Order（订单）**：订单主表，包含收货信息、订单状态、总金额等
- **OrderItem（订单项）**：订单商品明细

### 用户模块
- **Profile（用户资料）**：扩展 Django User 模型，支持买家/卖家角色区分

## 订单状态流程

```
待支付(pending) → 已支付(paid) → 已发货(shipped) → 已收货(delivered)
       ↓
   已取消(cancelled)
```

## 主要页面

1. **首页**：商品列表展示、分类导航
2. **商品详情页**：商品信息、加入购物车
3. **购物车**：商品列表、数量修改、去结算
4. **确认订单**：收货地址填写、订单摘要
5. **订单列表**：用户订单历史
6. **订单详情**：订单状态跟踪、收货确认
7. **登录/注册**：用户认证
8. **个人中心**：用户资料管理
9. **管理后台**：卖家商品、订单管理

## 开发说明

### 添加新商品分类
1. 通过 Django Admin 后台添加分类
2. 商品会自动按分类展示

### 卖家账号
- 注册时选择"卖家"用户类型
- 或通过 Admin 后台修改用户类型为 seller

### 图片上传
- 商品图片上传到 `media/products/` 目录
- 用户头像上传到 `media/avatars/` 目录

## License

MIT License
