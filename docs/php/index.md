---
title: PHP learning path
description: "Refactor a payment gateway in two steps. First supply a service from outside the class, then make the service replaceable."
icon: simple/php
---

# PHP

Refactor a payment gateway in two steps. First supply a service from outside the class, then make the service replaceable.

You need PHP 8 or later for these exercises and familiarity with classes and constructors. Run each file with `php filename.php`.

[Start the first lesson](dependency-injection.md){ .md-button .md-button--primary }

## Designing a replaceable payment service

- **[Dependency injection in PHP](dependency-injection.md)**<br>
    Move payment service construction outside a class and pass the service through its constructor.
- **[Inversion of control and PHP interfaces](inversion-of-control.md)**<br>
    Define a payment contract and switch service implementations without editing the gateway.

!!! note "Official Documentation"

    You can refer to the [official PHP documentation](https://www.php.net/manual/en/index.php) for more information.


## Reading List

- [Parallel Processing with PHP](https://dev.to/robertobutti/parallel-processing-with-php-why-how-and-when-33gh)
