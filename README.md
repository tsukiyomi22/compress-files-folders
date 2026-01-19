**README**
================

**Compress Files and Folders - ZIP Compression Utility**

A Python project that provides a utility for compressing files and folders using ZIP compression.

**Features:**

* Compress multiple files and folders at once
* Support for zip, gzip, and tar.gz formats
* Recursive folder compression
* Customizable compression levels

**Installation**
---------------

To install the required dependencies, run:

```bash
pip install -r requirements.txt
```

**Usage Examples**
-----------------

### Compression

```python
import compress_files

# Compress all files in the current directory to a zip file named 'output.zip'
compress_files.compress_files('*.txt', 'output.zip')

# Compress multiple files at once
files_to_compress = ['file1.txt', 'file2.txt']
compress_files.compress_files(files_to_compress, 'output.zip')
```

### Decompression

```python
import compress_files

# Decompress the zip file named 'output.zip' to a directory named 'uncompressed'
compress_files.decompress_file('output.zip', './uncompressed')
```

**License**
----------

This project is licensed under the MIT License. See [LICENSE](LICENSE) for more information.

**Contact**
---------

For any questions or contributions, please contact me at <your_email_address>.