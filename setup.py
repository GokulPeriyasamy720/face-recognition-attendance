from setuptools import setup, find_packages

setup(
    name="ai-attendance-system",
    version="1.0.0",
    description="AI-powered face recognition attendance system",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "Flask==2.3.3",
        "Flask-SQLAlchemy==3.0.5",
        "Flask-CORS==4.0.0",
        "opencv-python==4.8.1.78",
        "numpy==1.24.3",
        "pillow==10.0.1",
        "face-recognition==1.3.0",
        "SQLAlchemy==2.0.21",
        "python-dotenv==1.0.0",
        "Werkzeug==2.3.7",
        "Jinja2==3.1.2"
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
