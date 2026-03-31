## 框架介绍

- 本框架主要是基于 Python + pytest + selenium + Allure + loguru + 邮件通知/企业微信通知/钉钉通知 实现的WEB UI自动化框架。


## 二、POM介绍：

[Selenium官方解释](https://www.selenium.dev/zh-cn/documentation/test_practices/encouraged/page_object_models/)

**PO（page object）设计模式是在自动化中已经流行起来的一种易于维护和减少代码的设计模式. 在自动化测试中, PO对象作为一个与页面交互的接口. 测试中需要与页面的UI进行交互时, 便调用PO的方法. 这样做的好处是,
如果页面的UI发生了更改,那么测试用例本身不需要更改, 只需更改PO中的代码即可.**

- 全称叫做PageObject Module，页面对象模型，是目前业内公认的ui自动化测试领域下的最佳设计模式
- 本身是基于关键字驱动来做的二次升级。在执行测试的思维逻辑上发生了比较大的改变。
- 例如： 关键字驱动下，修改一个信息的流程是什么？ 访问url，点击关键元素，再通过各类元素操作行为，最终拼接成一整个测试流程。
- POM形态下，修改一个信息的流程：
    - 访问登录页，实现登录操作
    - 访问用户信息页，实现信息修改操作
- 在POM的形态下，核心关注点在于页面对象的操作。实现一个系统的业务流程，其实本质意义上而言就是多个页面的访问，以及各个页面的小流程进行拼接，最终形成完整流程。

## 三、实现功能

- 基于PO设计模式结合，该平台可实现测试用例的自动化执行及自动化测试报告的生成同时包括自动化测试执行时，用例失败的截图操作。
- 使用webdriver_manager自动下载webdriver，告别手动下载，再也不用担心webdriver版本问题了。
- 支持通过Grid指定一个或者多个浏览器，多个浏览器可同时运行。 
- 支持通过命令行指定运行环境，实现环境一键切换，解决多环境相互影响问题
- 采用loguru管理日志，可以输出更为优雅，简洁的日志
- 钉钉、企业微信通知: 支持多种通知场景，执行成功之后，可选择发送钉钉、或者企业微信、邮箱通知 待研究
- 使用pipenv管理虚拟环境和依赖文件，可以使用`pipenv install`一键安装依赖包。
- Allure测试报告
- 元素定位等操作简洁封装，随机数据，随机时间等操作封装

### POM的结构：

1. 基类：封装的常用关键字，但是有别于关键字驱动的关键字类,可封装业务操作。
2. 页面对象类：封装系统中的各个页面，以及页面的相关内容。是POM的核心层级,分为：页面元素类、页面业务类
3. 测试用例类：测试代码的管理 POM是针对于单个系统来进行测试的设计模式，所有的代码都是为了单独的这个系统来进行服务的，可以理解为是为指定的系统量身打造的测试框架。
4. 测试数据类：管理测试数据

### POM的优点：

PO设计模式具有以下优点:

- **测试代码与页面的定位代码（如定位器或者其他的映射）相分离.**
- **该页面提供的方法或元素在一个独立的类中, 而不是将这些方法或元素分散在整个测试中.**

### 总结:

- PO就是，以每个网页或者网页中的组件为单位，进行自动化代码的维护，可以和关键字驱动结合起来，进一步提高代码的可维护性和复用性。

## 四、目录结构
    ├── business_logic                  // 页面逻辑
    │   │    ├────course_module.py      // 题目页面逻辑
    │   │    └────discussion_module.py  // 评论逻辑
    │   │    └────xx.py  // xx逻辑
    ├────case_utils/ 测试框架相关工具类
    │    ├────__init__.py
    │    ├────allure_key.py  操作allure的相关方法
    │    ├────bussiness_key.py   业务常用工具
    │    └────get_driver_key.py   webdriver管理工具
    │    └────locator_key.py      元素定位关键字
    │    └────parameter_setting_key.py      元素定位关键字
    │    └────tools_key.py      随机数据等关键字
    ├────common_utils/  公共的工具类
    │    ├────__init__.py
    │    ├────dingding_handle.py   封装的钉钉机器人
    │    ├────files_handle.py   处理文件相关操作
    │    ├────get_results_handle.py   获取测试包报告数据
    │    ├────platform_handle.py  兼容不同平台的allure命令
    │    ├────send_result_handle.py  发送测试报告
    │    ├────wechat_handle.py  封装企业微信机器人
    │    ├────yagmail_handle.py  封装通过yagmail发送邮件的方法
    ├────config/
    │    ├────__init__.py
    │    ├────allure_config/
    │    │    ├────http_server.exe    http服务，用来放置在allure压缩包中，方便在不安装allure环境下打开allure报告
    │    │    ├────双击打开Allure报告.bat    .bat文件，用来放置在allure压缩包中，方便在不安装allure环境下打开allure报告
    │    ├────global_vars.py    保存的一些全局变量
    │    ├────path_config.py    项目路径管理
    │    └────inform_settings.py   配置文件
    │    └────models.py   定义的枚举
    ├── element                        // 元素层
    │   ├── gzhscoj_page.py
    ├── outputs                        // 测试报告层
    │   ├── log                        // 日志文件目录
    │   ├── report                     // allure测试数据、报告
    ├── test_case                      // 测试数据逻辑处理层
    │    ├────01case_index_test.py
    │    ├────02case_teams_test.py
    ├── conftest                       // 自定义fixture
    ├── db.ini                         // 数据库配置
    ├── Pipfile                        // 依赖库
    ├── pytest.ini                     // pytest标签定义 
    ├── Readme.md                      // help
    ├── main_run.py                    // 运行入口  

## 五、依赖库

```
pytest==7.2.1
allure-pytest==2.13.1
jsonpath==0.82
psycopg2==2.9.2
pytest-rerunfailures==10.2
pytest-xdist==2.5.0
Faker==13.15.1
selenium==4.0.0
PyYAML==6.0
yagmail = 0.15.293
requests==2.28.2
cassandra-driver==3.25.0
txdpy==4.5.4
loguru==0.7.0
```

## 六、安装教程

- 首先，执行本框架之后，需要搭建好 python、jdk、 allure环境

1. 搭建python（我的是3.12）教程：[http://c.biancheng.net/view/4161.html](http://c.biancheng.net/view/4161.html)

2. 搭建jdk环境：[https://www.cnblogs.com/zll-wyf/p/15095664.html](https://www.cnblogs.com/zll-wyf/p/15095664.html)

3.

安装allure：[https://blog.csdn.net/m0_49225959/article/details/117194318](https://blog.csdn.net/m0_49225959/article/details/117194318)

4. 通过Git工具clone代码到本地 或者 直接下载压缩包ZIP

5. 使用pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple 搭建环境

如上环境都已经搭建好了，包括框架依赖包也都安装好了。
