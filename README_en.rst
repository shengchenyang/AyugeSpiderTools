|logo|

.. |logo| image:: https://raw.githubusercontent.com/shengchenyang/AyugeSpiderTools/master/artwork/ayugespidertools-logo.svg
   :target: https://ayugespidertools.readthedocs.io/en/latest/
   :alt: ayugespidertools-logo
   :width: 480px

|version| |license| |python_support| |docs| |downloads| |codecov|

.. |version| image:: https://img.shields.io/pypi/v/ayugespidertools
   :target: https://pypi.org/pypi/ayugespidertools
   :alt: PyPI Version

.. |license| image:: https://img.shields.io/github/license/shengchenyang/AyugeSpiderTools
   :target: https://img.shields.io/github/license/shengchenyang/AyugeSpiderTools
   :alt: license

.. |python_support| image:: https://img.shields.io/badge/python-3.11%2B-blue
   :target: https://pypi.org/pypi/AyugeSpiderTools
   :alt: python support

.. |docs| image:: https://img.shields.io/readthedocs/ayugespidertools
   :target: https://ayugespidertools.readthedocs.io/en/latest/
   :alt: Read the Docs

.. |downloads| image:: https://img.shields.io/pypi/dm/ayugespidertools
   :target: https://pypistats.org/packages/ayugespidertools
   :alt: PyPI - Downloads

.. |codecov| image:: https://codecov.io/gh/shengchenyang/AyugeSpiderTools/graph/badge.svg?token=1QLOEW2NTI
   :target: https://app.codecov.io/gh/shengchenyang/AyugeSpiderTools
   :alt: codecov

`简体中文`_ | **English**

Documentation: https://ayugespidertools.readthedocs.io

Demo Project: https://github.com/shengchenyang/DemoSpider

❤️Sponsors
==========

.. container::

   .. rubric:: Proxy-Seller

   |proxy-seller|

   .. |proxy-seller| image:: https://raw.githubusercontent.com/shengchenyang/AyugeSpiderTools/master/artwork/proxy-seller.png
      :target: https://proxy-seller.com/?partner=E267408B50C74008
      :alt: proxy-seller
      :width: 160px

   .. pull-quote::
      `Proxy-Seller`_ offers residential, mobile, ISP and datacenter proxies with HTTP(S) \
      and SOCKS5 support and country and city targeting, and can be used with Scrapy proxy \
      middleware. Use promo code ``HOPLY15`` at checkout for a discount.

   Link: https://proxy-seller.com/?partner=E267408B50C74008

   Promo Code: HOPLY15

----------------------------------------------------------------------------------------

.. container::

   .. rubric:: RDP.Monster

   |rdp.monster|

   .. |rdp.monster| image:: https://rdp.monster/kit/en/classic-728w90.gif
      :target: https://rdp.monster/?ref=E20D0798
      :alt: rdp.monster: Windows RDP & VPS
      :width: 728px
      :height: 90px

   .. pull-quote::
      `rdp.monster`_: Windows RDP and Linux VPS for running your spiders 24/7: ready in \
      about 10 seconds, no KYC, pay with Alipay or crypto. 10% off your first order with \
      code ``AYUGE10``.

   Link：https://rdp.monster/?ref=E20D0798

   Promo Code: AYUGE10

Overview
========

   Designed to simplify Scrapy development and maintenance.

Includes built-in common middlewares and pipelines. **AyuItem** supports dynamic field \
assignment, eliminating the need to update `pipelines`, `scrapy.Item`, and other components \
whenever fields are added or modified. Provides customizable data update and deduplication \
rules. Offers centralized configuration management with support for both local and remote \
configuration sources. **RabbitSpider** enables distributed task dispatching via message \
queues (RabbitMQ). And many more features to streamline your Scrapy workflow.

Highlights
==========

- **Project Scaffolding and Templates**: Quickly create Scrapy projects and spiders using \
  `startproject` and `genspider`. Includes multiple built-in spider templates and supports \
  custom templates.
- **Dynamic Items and Database Deduplication**: `AyuItem` supports dynamic field assignment \
  without predefined fields. Custom deduplication and update rules are supported for MySQL, \
  MongoDB, PostgreSQL, and Oracle.
- **Multi-Database Support**: Built-in storage pipelines for MySQL, MongoDB, PostgreSQL, \
  Oracle, and Elasticsearch.
- **Message Publishing and Task Distribution**: Supports message publishing via Kafka and \
  RabbitMQ, as well as distributed deployments powered by RabbitMQ.
- **Request Middleware**: Supports `aiohttp` and `curl_cffi` request handlers, along with \
  randomized User-Agent rotation, generic proxy support, and automatic retries.
- **Configuration Management**: Manage project settings through `.conf` files or retrieve \
  remote configuration from Consul or Nacos.

Installation
============

   quick start:

.. code:: bash

   pip install ayugespidertools

-------------------------------

   Optional installation 1, install all database-related dependencies:

.. code:: bash

   pip install ayugespidertools[database]

-------------------------------

   Optional installation 2: Install all dependencies with the following command:

.. code:: bash

   pip install ayugespidertools[all]

Note: For detailed installation instructions, please see `Installation Guide`_.

Usage
=====

   Developers only need to generate a sample template according to the command, and then \
   configure the relevant settings.

Here's an example of how to use it in a GIF:

.. image:: https://raw.githubusercontent.com/shengchenyang/AyugeSpiderTools/master/examples/ayugespidertools-use.gif
   :alt: ayugespidertools-use.gif

The steps in the above GIF are explained as follows:
::

   # View library version
   ayuge version

   # Create project
   ayuge startproject <project_name>

   # Enter the project root directory
   cd <project_name>

   # Replace (or overwrite) with the actual configuration .conf file:
   # This is just for demonstration purposes. Normally, you can simply fill in the
   # required configuration in the .conf file under the VIT path.
   cp /root/mytemp/.conf DemoSpider/VIT/.conf

   # Generate spider script
   ayuge genspider <spider_name> <example.com>

   # Run script
   scrapy crawl <spider_name>
   # Note: you can also use ayuge crawl <spider_name>

Please refer to the tutorial in the `DemoSpider`_ project or the `readthedocs`_ documentation for specific scenario examples. The
following scenarios are currently supported:
::

   0).The following scenarios all support obtaining configuration from nacos or consul, no more examples.

   Scenario of storing data in Mysql:
   + 1).demo_one: Get mysql configuration from .conf.
   + 3).demo_three: Get mysql configuration from consul.
   + 21).demo_mysql_nacos: Get mysql configuration from nacos.
   + 5).demo_five: Twisted asynchronous storage example.
   + 24).demo_aiomysql: Asynchronous storage example implemented with aiomysql.
   + 13).demo_AyuTurboMysqlPipeline: Example of using synchronous connection pooling with MySQL.

   Scenario of storing data in MongoDB:
   + 2).demo_two: Get mongodb configuration from .conf.
   + 4).demo_four: Get mongodb configuration from consul.
   + 6).demo_six: Twisted asynchronous storage example.
   + 17).demo_mongo_async: Asynchronous storage example implemented with motor.

   Scenario of storing data in PostgreSQL(need to install ayugespidertools[database]):
   + 22).demo_nine: Get postgresql configuration from .conf.
   + 23).demo_ten: Twisted asynchronous storage example.
   + 27).demo_eleven: Asynchronous storage example.

   Scenario of storing data in ElasticSearch(need to install ayugespidertools[database]):
   + 28).demo_es: synchronous storage example.
   + 29).demo_es_async: Asynchronous storage example.

   Scenario of storing data in Oracle(need to install ayugespidertools[database]):
   + 25). demo_oracle: synchronous storage example.
   + 26). demo_oracle_twisted: Twisted asynchronous storage example.
   + 36). demo_oracle_async: Asynchronous storage example.

   - 7).demo_seven: Scenarios using requests to request (this feature has been removed, and using aiohttp is recommended instead)
   + 8).demo_eight: Scenario of storing data in both MySQL and MongoDB at the same time.
   + 9).demo_aiohttp_example: Scenarios using aiohttp to request.
   + 10).demo_aiohttp_test: Example of using scrapy aiohttp in a specific project.
   + 39).demo_curl_cffi: Scenarios using curl_cffi to request.

   - 11).demo_proxy_one: Example of using dynamic tunnel proxy with "kuaidaili.com".(removed)
   - 12).demo_proxy_two: Example of using dedicated proxies with "kuaidaili.com".(removed)
   + 37).demo_proxy: Universal proxy middleware.
   + 14).demo_crawl: Example of supporting scrapy CrawlSpider.

   # Example of supporting Item "Loaders feature" in this library
   + 15).demo_item_loader: Example of using Item Loaders in this library.
   - 16).demo_item_loader_two: Deleted, you can view demo_item_loader, it is very convenient to use Item Loaders.

   + 18).demo_mq: Template example of storing data in RabbitMQ.
   + 35).demo_mq_async: Asynchronous template example of storing data in RabbitMQ.
   + 19).demo_kafka: Template example of storing data in Kafka.
   + 20).demo_file: Example of using this library pipeline to download images and other files to local.
   + 30).demo_file_sec: Self-implemented image download example.
   + 31).demo_oss: Example of using this library pipeline to upload to oss.
   + 32).demo_oss_sec: Self-implemented oss upload example.
   + 33).demo_oss_super: MongoDB storage scenario oss upload field supports list type.
   + 34).demo_conf: Supports obtaining custom configuration from .conf.
   + 38).demo_mq_task: Supports obtaining acquisition tasks from MQ.

Awesome Demo
============

An example of quickly realizing distributed development: demo_s. Please view the detailed \
introduction in the `DemoSpider`_ project. The running example picture is:

.. image:: https://raw.githubusercontent.com/shengchenyang/AyugeSpiderTools/master/examples/ayugespidertools-async-demo.png
   :alt: async-demo

It is now more recommended to use the method in the demo_mq_task example to implement \
distributed deployment.

Run Through The Test
====================

Prerequisite: You need to create a .conf file in the VIT directory of the tests, and an \
example file has been provided. Please fill in the required content for testing, then:

- You can directly use tox to run the tests.
- As this library is developed with `uv`_, you can simply run make start in a new \
  environment, and then manually run the target test or the pytest command for testing.
- Alternatively, you can use the make tool, run make start, and then make test.

Things You Might Care About
===========================

1. If you find that the implementation of certain features in certain scenarios does not \
   meet your expectations and you want to modify or add custom functionality, such as removing \
   unused modules or modifying the library name, you can modify it yourself and then build it.

2. This library mainly promotes the scrapy extension function. When using this library,\
   it will not affect your scrapy project and other components.

   You can use this library to develop native scrapy, or you can use scrapy style to develop,\
   but it is still recommended to use the style development in the `DemoSpider`_ example.\
   Will not cause excessive migration costs to developers.

3. You have complex storage requirements for (media) resource fields in your item! Or do \
   you need support for other types of object cloud storage? How can I implement this easily?

   1. Since this is a Scrapy project, it is more advisable to use standard storage scenarios \
      in combination with a custom Scrapy pipeline to handle resource upload fields in your \
      item. This retains the library's generality and convenience while achieving flexibility \
      for your specific needs.
   2. You can also enable synchronous item publishing to RabbitMQ in your spider, then \
      use a new AyuRabbitMQSpider to execute tasks that require a high degree of customization.

4. Code test coverage is a bit low, should you consider increasing it?

   Regardless, don’t worry, I will use it in conjunction with automated testing of local services.

Features
========

- [✓] Scenarios for extending the functionality of Scrapy:

  - [✓] Scrapy script runtime information statistics and project dependency table collection \
    statistics can be used for logging and alerts.
  - [✓] Custom templates that generate template files suitable for this library when using \
    ayuge startproject <projname> and ayuge genspider <spidername>.
  - [✓] Get project configuration from remote application management service.

    - [✓] Get project configuration from consul.
    - [✓] Get project configuration from nacos(Note: Priority is lower than `consul`).
  - [✓] Proxy middleware (dedicated proxy, dynamic tunnel proxy).
  - [✓] Random User-Agent middleware.
  - [✓] Use the following tools to replace scrapy's Request for sending requests:

    - [✓] requests: Using the synchronous library requests will reduce the efficiency \
      of scrapy.（This feature has been removed, and using aiohttp is now recommended instead.）
    - [✓] aiohttp: Integrated the coroutine method of replacing scrapy Request with aiohttp.
    - [✓] curl_cffi: Integrated the coroutine method of replacing scrapy Request with curl_cffi.
  - [✓] Adaptation for scenarios where storage is done in Mysql:

    - [✓] Automatically create the required databases, tables, field formats, and field \
      comments for scenarios where Mysql users need to be created.
  - [✓] Adaptation for scenarios where storage is done in MongoDB.
  - [✓] Adaptation for scenarios where storage is done in PostgreSQL.
  - [✓] Adaptation for scenarios where storage is done in ElasticSearch.
  - [✓] Adaptation for scenarios where storage is done in Oracle.
  - [✓] oss uploads scene adaptation.
  - [✓] Examples of asyncio syntax support and third-party library support for async:

    - [✓] Example of using asyncio and aiohttp in a spider script.
    - [✓] Example of using asyncio and aioMysql in a pipeline script.
  - [✓] Integration of data push functions for Kafka, RabbitMQ, etc.
- [✓] Common development scenarios:

  - [✓] Concatenation of sql statements.
  - [✓] Formatting data processing, such as removing web page tags, removing unnecessary spaces, etc.
  - [✓] Methods for restoring font-encrypted text to its original form to bypass anti-spider measures:

    - [✓] Based on mapping of font files such as ttf and woff, or combined with css, etc.

      - [✓] For font files where the mapping relationship can be found directly in \
        the xml file, you can export the mapping using the `FontForge`_ tool.
      - [✓] For font files where the mapping relationship cannot be found, OCR recognition \
        (with less than 100% accuracy) is generally used. First, each mapping is exported \
        as a png using fontforge, and then various methods are used for recognition.
      - [✓] Part of the font anti-crawling function has been migrated to the FontMapster project.
  - [✓] Processing of HTML data, including removal of tags, invisible characters, and \
    conversion of special characters to normal display, etc.
  - [✓] Common methods for processing image CAPTCHA:

    - [✓] Methods for recognizing the distance of the missing part of a slider captcha \
      (with multiple implementation options).
    - [✓] Methods for generating a trajectory array based on the distance of a slider.
    - [✓] Identification of the position and click order of click-based CAPTCHAs.
    - [✓] Example methods for restoring images that have been randomly disordered and mixed up.

Notice: I will include the function demo in the `readthedocs`_ documentation to avoid \
overwhelming this section with too much content.

Thanks
======

- `scrapy`_

Support & Contribute
====================

.. list-table::
   :align: center
   :widths: 20 40 40

   * - **WeChat Pay**
     - **Alipay / PayPal / Google Pay (Afdian)**
     - **Issues & PRs**
   * - .. image:: https://github.com/shengchenyang/AyugeSpiderTools/raw/master/artwork/ayugespidertools-donating.jpg
          :width: 250px
          :alt: Alipay / PayPal / Google Pay
     - `View Sponsorship Plans <https://afdian.com/a/ayuge/plan>`_
     - `Issues`_ · `PR`_

.. _简体中文: https://github.com/shengchenyang/AyugeSpiderTools/blob/master/README.rst
.. _Installation Guide: https://ayugespidertools.readthedocs.io/en/latest/intro/install.html
.. _DemoSpider: https://github.com/shengchenyang/DemoSpider
.. _readthedocs: https://ayugespidertools.readthedocs.io/en/latest/
.. _uv: https://docs.astral.sh/uv/
.. _fontforge: https://github.com/fontforge/fontforge/releases
.. _scrapy: https://github.com/scrapy/scrapy
.. _Issues: https://github.com/shengchenyang/AyugeSpiderTools/issues
.. _PR: https://ayugespidertools.readthedocs.io/en/latest/additional/contributing.html
.. _Proxy-Seller: https://proxy-seller.com/?partner=E267408B50C74008
.. _rdp.monster: https://rdp.monster/?ref=E20D0798
