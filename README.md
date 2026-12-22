# File Organizer

A Python-based automation tool that organizes files into categorized folders based on their file extensions, reducing manual file management.

## Features

- Automatically categorizes files by extension.
- Organizes images, videos, documents, audio, and other file types.
- Creates category folders automatically.
- Moves files into their respective directories.
- Reduces manual file organization.

## Technologies Used

- Python
- OS Module
- Shutil Module
- File Handling
- Automation

## Project Structure

```text
File-Organizer/
├── organizer.py
├── README.md
└── sample_files/
```

## How It Works

1. Scans the target directory.
2. Identifies file extensions.
3. Categorizes files accordingly.
4. Creates the required folders.
5. Moves files into their respective folders.

## Example

**Before organizing:**

```text
Downloads/
├── photo.jpg
├── report.pdf
├── video.mp4
├── music.mp3
└── notes.txt
```

**After organizing:**

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   ├── report.pdf
│   └── notes.txt
├── Videos/
│   └── video.mp4
└── Audio/
    └── music.mp3
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/J-CODEXX/File-Organizer.git
```

### 2. Navigate to the project

```bash
cd File-Organizer
```

### 3. Run the program

```bash
python organizer.py
```

## Requirements

- Python 3.x
- No external dependencies required.

## Future Improvements

- Graphical user interface
- Custom file categories
- Duplicate file detection
- Undo functionality
- Automatic directory monitoring
- Activity logging

## Learning Outcomes

- Python filesystem operations
- File and directory management
- Automation using built-in modules
- Exception handling
- Practical problem-solving

## Author

**Jithu George**

[GitHub Profile](https://github.com/J-CODEXX)
