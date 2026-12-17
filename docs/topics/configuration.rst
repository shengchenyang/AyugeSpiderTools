.. _topics-configuration:

=============
Configuration
=============

AyugeSpiderTools 将项目中所依赖的敏感配置信息放入了当前项目 ``<project_dir>/<project_name>`` 的 \
VIT 下的 .conf 文件中独立管理。当然，你也可以在项目中自定义 VIT_DIR 参数来决定配置文件 .conf 的路径。

.. note::

   - VIT 是 very import things 的意思，VIT_DIR 路径下的 .conf 用于保存一些项目运行所依赖的重要配置\
     和自定义配置内容；
   - VIT_DIR 参数可以自定义，但此文件夹中的 .conf 文件不支持修改和自定义文件名。

若你有很多的 Scrapy 项目需要统一管理，可以选择以下方式：

- 如果是单机多项目的情况，你可以指定 VIT_DIR 参数为此机器上的统一地址即可。
- 如果是多机多项目的情况，更推荐使用本库的 consul 或 nacos 服务来远程配置和管理，灵活性更高。

下面来介绍 .conf 文件中的配置内容：

Introduction
============

.conf 文件配置格式使用 ini，具有易编写易解析易维护的优点，python 也有方便且成熟的自带库 `configparser`_ \
支持。startproject 生成的 .conf 的示例文件中，各 section 中的配置不是必须都要设置才行，你不需要的或\
者只想使用项目中的默认设置而快速上手时，可只设置必须参数即可，不需要的设置可以保持注释状态或直接删除。

以下以 ``VIT/.conf`` 模板中的部分配置为例，展示本地 .conf 中 ini 配置在 Nacos 和 Consul 的其他 INI，\
JSON，YAML 的对应配置。推荐使用适用性更广的 INI 或 JSON 方式，本地的 .conf 的 INI 配置可在 Nacos 和 \
Consul 中无缝使用。

.. tab-set-code::
   :no-sync:

   .. code-block:: ini

      [mongodb:uri]
      uri=mongodb://user:password@host:port/database?authSource=*&authMechanism=*

      [custom_section]
      custom_option=custom_value
      custom_int=1
      custom_bool=true
      custom_float=3.1415926

   .. code-block:: json

      {
        "mongodb:uri": {
          "uri": "mongodb://user:password@host:port/database?authSource=*&authMechanism=*"
        },
        "custom_section": {
          "custom_option": "custom_value",
          "custom_int": 1,
          "custom_bool": true,
          "custom_float": 3.1415926
        }
      }

   .. code-block:: yaml

      mongodb:uri:
        uri: mongodb://user:password@host:port/database?authSource=*&authMechanism=*
      custom_section:
        custom_option: custom_value
        custom_int: 1
        custom_bool: true
        custom_float: 3.1415926

   .. code-block:: hcl

      # 不再支持 hcl 的格式解析，推荐使用 ini，json 或 yaml 的方式。

   .. code-block:: xml

      <!-- 不再支持 xml 的格式解析，推荐使用 ini，json 或 yaml 的方式。 -->

.. versionchanged:: VERSION

.. note::

   在此版本中去除了 xml 和 hcl 格式的解析，只保留使用度更高的 INI，JSON 和 YAML 格式，其中 JSON、YAML \
   和 INI 的 ``[xx:yy]`` 等写法风格兼容。

   注意，不要在 Nacos 和 Consul 上使用 XML 和 HCL 的配置，即使本库的旧版本也是有兼容问题。

.. versionadded:: VERSION

.. note::

   支持本地 .conf 的配置直接在 Nacos 和 Consul 中无缝使用，方便用户在多配置管理场景中使用。

   注意，在 Nacos 配置 INI 时选择 TEXT 格式，然后 .conf 中 [nacos] 的 format 要设置为 ini 即可；Consul \
   则直接设置后，同样设置 .conf 中 [consul] 的 format 为 ini 即可。

   但是 Consul 推荐在较新版本中使用 INI 格式，因为 Consul 旧版本只有 JSON，HCL，YAML 和 XML 的方式，\
   但是我测试旧版本可以随便选格式直接传 INI 格式也可以，只是会影响 Consul 的 UI 语法告警而程序运行正常。

[nacos]
=======

`Nacos`_ 可用于远程配置管理服务，可以更敏捷和容易地管理微服务平台。需要设置 scrapy 的 \
:ref:`APP_CONF_MANAGE <setting-app-conf-manage>` 参数才能开启此功能。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "url", "_", "nacos 服务对应的链接，若有鉴权参数请在 url 中构建。"
   "format", "参数可选 ini，json，yaml", "nacos url 配置中对应的格式解析方法，支持 ini, json，
   yaml 解析。请优先使用 ini 和 json 来解析，yaml 解析需要安装 ayugespidertools[all] 依赖。"
   "token", "可选，默认空", "用于配置 nacos v3 版本 accessToken 参数。"

.. versionadded:: 3.19.0

.. note::

   之前版本中是不需要一个独立的 token 参数来单独保存 nacos accessToken 的，因为 nacos 的 v1 和 v2 \
   版本中 accessToken 都是在 url 中构建的，现在 v3 版本也需要 token 参数来管理了，是向后兼容的，不影\
   响之前 v1 和 v2 的方式。

[consul]
========

`Consul`_ 的配置管理功能同 nacos，是本库提供的另一选择。但请注意：consul 比 nacos 的优先级更高，如果\
两者都配置了会优先使用 consul 配置。不同的是配置中的鉴权 token 参数独立了出来。需要设置 scrapy 的 \
:ref:`APP_CONF_MANAGE <setting-app-conf-manage>` 参数才能开启此功能。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "url", "_", "consul 服务对应的链接。"
   "format", "参数可选 ini，json，yaml", "consul url 配置中对应的格式解析方法，支持 ini，json，
   yaml 解析，推荐 ini 解析格式。yaml 解析需要安装 ayugespidertools[all] 依赖。"
   "token", "可选，默认空", "consul token 参数。"

[mysql]
=======

用于 mysql 存储相关场景中使用，比如创建对应的数据库连接来用于去重，创建数据库连接来解决表格缺失，字段缺失\
等问题。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "user", "_", "_"
   "password", "_", "_"
   "database", "_", "链接的数据库名称，在非 aiomysql 场景下，当 database 不存在时会用当前 user 创
   建所需库表及字段等。"
   "host", "可选，默认 localhost", "_"
   "port", "可选，默认 3306", "_"
   "engine", "可选，默认 InnoDB", "自动创建数据库和数据表时需要的参数"
   "collate", "可选，默认 utf8mb4_general_ci", "自动创建数据库和数据表时需要的参数"
   "charset", "可选，默认 utf8mb4", "自动创建数据库和数据表时需要的参数"
   "odku_enable", "可选，默认 false", "是否开启 ON DUPLICATE KEY UPDATE 功能"
   "insert_ignore", "可选，默认 false", "是否开启 INSERT IGNORE 功能"

.. note::

   - charset 参数选择有 utf8mb4，gbk，latin1，utf16，utf16le，cp1251，euckr，greek，charset \
     要与 collate 参数匹配。
   - 其中 engine，charset，collate 为自动创建数据库和数据表时需要的参数，可随意配置或默认即可，也可提\
     前手动创建好表，也可后续手动修改。

[mongodb:uri]
=============

mongodb 链接的 uri 配置方式。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "uri", "_", "mongoDB uri"

[mongodb]
=========

mongodb 链接的普通方式，[mongodb:uri] 和 [mongodb] 按需选择一种即可。 若两种都设置了，会优先从 mongodb:uri \
中获取配置。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "database", "_", "_"
   "user", "_", "_"
   "password", "_", "_"
   "host", "可选，默认 localhost", "_"
   "port", "可选，默认 27017", "_"
   "authsource", "可选，默认 admin", "_"
   "authMechanism", "可选，默认 SCRAM-SHA-1", "_"

[postgresql]
============

用于 postgresql 存储相关场景中使用，比如创建对应的数据库连接来用于去重，创建数据库连接来解决表格缺失，字\
段缺失等问题。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "user", "_", "_"
   "password", "_", "_"
   "database", "_", "_"
   "host", "可选，默认 localhost", "_"
   "port", "可选，默认 5432", "_"
   "charset", "可选，默认 UTF8", "同 mysql 一样，用于在表不存在而创建时需要，可随意配置，后续也可手动修改。"

[elasticsearch]
===============

用于 elasticsearch 存储相关场景中使用，也具有对应的 es_engine，es_engine_conn 来用于存储前的去重\
(查询及更新等自定义)逻辑。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "hosts", "_", "若有多个，用逗号分隔，比如 https://x.x.x.x:9200,https://x.x.x.x:9201"
   "index_class", "默认 {'settings':{'number_of_shards': 2}}", "es Document 中的配置"
   "user", "默认 elastic", "_"
   "password", "默认 elastic", "_"
   "init", "是否初始化 es Document，默认 false", "是否创建 es 索引，此设置一般只在第一次运行项目时
   打开，或者选择手动创建并配置此参数永远为 false。"
   "verify_certs", "默认 false", "证书验证，推荐开启"
   "ca_certs", "默认 None", "ca_certs 路径"
   "client_cert", "默认 None", "client_cert 路径"
   "client_key", "默认 None", "client_key 路径"
   "ssl_assert_fingerprint", "默认 None", "es 启动中的 HTTP CA certificate SHA-256 fingerprint 参数"

.. note::

   - ca_certs，client_cert，client_key，ssl_assert_fingerprint 中只用配置一个即可，若 verify_certs \
     设置为 false 则都不用配置以上参数，但推荐开启此参数。
   - index_class 配置中不建议包含 name 参数，而是通过 AyuItem 中的 _table 来设置，AyuItem 会覆盖 \
     index_class 中的 name 配置。

[mq]
====

推送到 RabbitMQ 场景所需的参数。以下配置参数与 `pika`_ 和 `aio-pika`_ 中一致，请自行对照查看。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "virtualhost", "_", "_"
   "queue", "_", "_"
   "exchange", "_", "_"
   "routing_key", "_", "_"
   "username", "可选，默认 guest", "_"
   "password", "可选，默认 guest", "_"
   "host", "可选，默认 localhost", "若有多个，用逗号分隔。比如 x.x.x.x,y.y.y.y"
   "port", "可选，默认 5672", "_"

.. warning::

   在 ayugespidertools 版本 3.11.2 及以上，只有 AyuMQPipeline (pika) 才支持 host 通过 , 分割来\
   适配集群模式；而 AyuAsyncMQPipeline (aio-pika) 的场景不支持以逗号分隔的 host 参数，若需要集群支\
   持请查看 aio-pika 文档。为了通用性，你可以将 AyuMQPipeline 的集群模式设置的和 AyuAsyncMQPipeline \
   一样。

.. note::

   以上内容是在标准场景下的配置，但是有时候用户只想推送到 queue 中而不关心或不绑定到 exchange，那么就存\
   在两种情况，接下来分别介绍这两种场景。

如果是标准场景，推送的 queue 有绑定的 exchange，那么你需要完整地配置他们，示例如下：

.. code-block:: ini

   [mq]
   virtualhost=这里填入 virtualhost
   queue=这里填入推送到的 queue
   exchange=这里填入推送到的 queue 所绑定的 exchange
   routing_key=这里填入绑定时的 routing_key
   username=guest
   password=guest
   host=localhost
   port=5672

当不需要绑定 exchange 时，这时候需要注意，如果 ayugespidertools 版本在 3.11.1 及以下，需要的配置示例\
如下：

.. code-block:: ini

   ; 需要将 exchange 设置为空，routing_key 设置与 queue 值一致。
   [mq]
   virtualhost=ayuge
   queue=ayuge_sec_queue
   exchange=
   routing_key=ayuge_sec_queue
   username=guest
   password=guest
   host=localhost
   port=5672

如果 ayugespidertools 版本在 3.11.2 及以上，需要的配置更简约，示例如下：

.. code-block:: ini

   ; 不需要的 exchange 和 routing_key 参数可以移除了，或者注释掉它们。
   [mq]
   virtualhost=这里填入 virtualhost
   queue=ayuge_sec_queue
   username=guest
   password=guest
   host=localhost
   port=5672

.. note::

   旧写法依然适用于最新的版本，只是最新的写法更加易维护，不必担心兼容问题。

[oracle]
========

用于 oracle 存储相关场景中使用，比如创建对应的数据库连接来用于去重，但不会处理数据库表及字段缺失等错误，\
请提前创建好，因为其部分报错不如 mysql 及 postgresql 那样清晰明了，虽然也能解决，但必要性不高。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "user", "_", "_"
   "password", "_", "_"
   "service_name", "_", "_"
   "host", "可选，默认 localhost", "_"
   "port", "可选，默认 1521", "_"
   "encoding", "可选，默认 utf8", "oracledb 的链接参数。"
   "thick_lib_dir", "可选，默认 false", "oracledb 的 thick_mode 所需参数，按需配置。"
   "disable_oob", "可选，默认 false", "oracledb 的 thick_mode 所需参数，按需配置。"
   "authentication_mode", "可选，默认 DEFAULT", "oracledb 的 authentication_mode 所需参数，按需配置。"
   "pool_min", "可选，默认 10", "连接池最少连接数。"
   "pool_max", "可选，默认 20", "连接池最多连接数。"
   "pool_increment", "可选，2", "连接不足时，每次尝试增加的连接数。"
   "pool_timeout", "可选，60", "连接空闲时长，超过时连接可以被回收。"

.. versionadded:: 3.16.0

.. note::

   disable_oob 是一个默认 false 的布尔值，用于控制是否禁用 Oracle 的 Out-of-Band Break(OOB) 功能。该参数仅在 python-oracledb 的 \
   Thin 模式下生效。

.. versionadded:: 3.18.0

.. note::

   pool_min，pool_max，pool_increment 和 pool_timeout 是在使用 AyuAsyncOraclePipeline 时可自定义连接池的配置，非必需参数，可按需\
   设置。

[kafka]
=======

推送到 kafka 场景所需的参数。以下配置参数与 `kafka-python`_ 中一致，请自行对照查看。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "bootstrap_servers", "若有多个，用逗号分隔。比如 x.x.x.x:9092,x.x.x.x:9093", ""
   "topic", "_", "_"
   "key", "_", "_"
   "security_protocol", "默认值 SASL_PLAINTEXT", "若不需要可删除"
   "sasl_mechanism", "默认值 PLAIN", "若不需要可删除"
   "user", "用户", "若不需要可删除"
   "password", "密码", "若不需要可删除"

[kdl_dynamic_proxy]
===================

快代理动态代理配置参数。

.. warning::

   已经删除此代理提供商的示例了，改为更通用的代理中间件示例了。

[kdl_exclusive_proxy]
=====================

快代理独享代理配置参数。

.. warning::

   同样地，已经删除此代理提供商的示例了，改为更通用的代理中间件示例了。

[proxy]
===================

通用的代理配置参数，可以更方便地设置静态代理，动态代理等参数，更通用。当然你可以通过本库支持的自定义配置\
解析功能来自行实现定制代理功能，你也可以使用本库支持的使用 aiohttp 请求的方式在 yield AiohttpRequest \
时设置代理参数，请自行选择喜欢的方式。示例请查看 DemoSpider 项目中的 demo_proxy。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "proxy", "_", "代理提供商给的代理地址，格式为http://user:password@host:port。"

[oss:ali]
=========

上传到阿里云 oss 的配置参数。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "access_key", "_", "阿里云 access_key_id"
   "access_secret", "_", "阿里云账号对应的 access_key_secret"
   "endpoint", "_", "填写 Bucket 所在地域对应的 Endpoint"
   "bucket", "_", "Bucket"
   "region", "_", "填写 endpoint 对应的 region"
   "doc", "_", "需要操作的文件夹目录，比如 file/img，为可选参数。"
   "upload_fields_suffix", "规则字段，默认为 _file_url", "上传到 oss 的字段规则，包含
   upload_fields_suffix 后缀的字段会上传到 oss。"
   "oss_fields_prefix", "规则字段，默认为 _ ", "上传到 oss 的字段生成的新字段规则，会在原字段添加
   oss_fields_prefix 前缀。"
   "full_link_enable", "是否开启完整链接，默认 false", "为是否保存完整的 oss 文件链接。"

.. note::

   遵守规则时的 oss 上传逻辑时使用，详细介绍请在 :ref:`item 的规则 <topics-items-yield-item>` 部\
   分中查看，更复杂的需求也可根据示例自行实现。具体请看 demo_oss，demo_oss_sec 和 demo_oss_super 的\
   场景示例。请自行选择可接受的风格。

.. versionadded:: 3.17.0

   region 是 endpoint 对应的值，具体请在 https://www.alibabacloud.com/help/zh/oss/user-guide/regions-and-endpoints \
   中查看。默认为空，然后代码会添加自动获取来保持与旧版本的功能保持一致，但尽量手动配置此参数。

[spider:<spider_name>]
=======================

用于在使用 AyuRabbitMQSpider 时定义对应的任务队列信息。

.. csv-table::
   :header: "参数名", "参数备注", "描述"
   :widths: 10, 15, 30

   "name", "_", "当前 spider 名称，只用于记录而已"
   "task_mq", "_", "当前 spider 的任务队列的配置名，不是指队列名"
   "result_mq_queue1", "_", "这里是自定义参数，只是表明用户可以用于推送结果到不同队列，用于以 mq 为\
   基础的项目。"
   "result_mq_queue2", "_", "同 result_mq_queue1"

.. note::

   配置中的 task_mq 就是指对应的任务队列的配置名，比如 task_mq 设置为 demo_mq_task_mq，那么就需要在\
   .conf 中配置 [demo_mq_task_mq]，而且其中的配置参数和 [mq] 中的一致。

[custom_section]
================

用于自定义配置：

.. note::

   - 一些 scrapy 第三方扩展需要在 settings.py 中设置一些配置，涉及到 host，密码等隐私配置，直接展示\
     在 settings.py 里是不可接受的，这里提供一种方法来解决；
   - 注意：你可以在 .conf 中配置多个自定义 section 部分来满足不同场景。即这里的 ``custom_section`` \
     非固定名称，可自定义设置，也可设置多个自定义配置来方便区分管理。

在 settings.py 或 spider 等脚本中赋值重要参数时，可以从 VIT_DIR 的 .conf 中获取自定义配置内容，来达\
到隐藏隐私内容和保持配置内容统一存放的目的；比如在 .conf 中自定义配置以下内容：

.. code:: ini

   [custom_section]
   custom_option=custom_value
   custom_int=1
   custom_bool=true
   custom_float=3.1415926

那么，可以在程序任意地方通过 get_cfg 来获取自定义部分：

.. code-block:: python

   from ayugespidertools.config import get_cfg

   _my_cfg = get_cfg()
   custom_option = _my_cfg["custom_section"].get("custom_option", "no_custom_value")
   custom_int = _my_cfg["custom_section"].getint("custom_int", 0)
   custom_bool = _my_cfg["custom_section"].getboolean("custom_bool", False)
   custom_float = _my_cfg["custom_section"].getfloat("custom_float", 3.14)

.. _configparser: https://docs.python.org/3/library/configparser.html
.. _Nacos: https://nacos.io
.. _Consul: https://consul.io
.. _pika: https://pika.readthedocs.io/en/stable/
.. _aio-pika: https://docs.aio-pika.com/
.. _kafka-python: https://kafka-python.readthedocs.io/en/master/
