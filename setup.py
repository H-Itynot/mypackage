from setuptools import setup, find_packages


setup(
    name='mypackage',
    version='0.1.0',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example Python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/yourusername/mypackage',
    author='Your Name',
    author_email='your.email@example.com'

)