import shutil
import pytest
import os

if __name__ == '__main__':

    pytest.main([
        '-s',
        '-v',
        '--alluredir=./report/temp',
        './testcase',
        '--clean-alluredir',
        '--junitxml=./report/results.xml'
    ])

    if os.path.exists('./environment.xml'):
        shutil.copy('./environment.xml', './report/temp')

    os.system('allure serve ./report/temp')