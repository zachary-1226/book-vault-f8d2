# 图书保管库系统 (book-vault-f8d2)

这是一个由 Zachary 独立开发的高效、实用的本地私有图书管理与资产记录系统，旨在方便地管理书籍信息、出版商和价格。

## 如何运行

1. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

2. **配置数据库**
   请在 `library/library/settings.py` 中配置您的本地 MySQL 连接参数（用户和密码）。

3. **启动系统**
   ```bash
   python book_vault_runner.py
   ```
