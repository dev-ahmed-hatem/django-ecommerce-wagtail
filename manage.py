#!/usr/bin/env python
import os
import sys

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "snipcartwagtaildemo.settings.dev")

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
