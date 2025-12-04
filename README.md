This password manager must be kept inside a single folder, because it automatically creates two files:

data.json – encrypted data storage

key.key – encryption key

Required libraries:

import random
import os
import time
from getpass import getpass
from cryptography.fernet import Fernet
import json
