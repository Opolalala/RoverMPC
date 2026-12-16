from setuptools import find_packages, setup

package_name = 'huskey_mpc'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='opola',
    maintainer_email='nujhatunnawar@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'path_publisher = huskey_mpc.path_publisher:main',
            'mpc_controller = huskey_mpc.mpc_controller:main',
            'fake_rover = huskey_mpc.fake_rover:main',
        ],
    },
)
