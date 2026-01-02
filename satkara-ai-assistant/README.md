# Satkara AI Assistant

Satkara is an AI assistant designed to help users manage their daily tasks, access information, and interact through voice commands. It utilizes face recognition for personalized interactions and integrates various utilities to enhance user experience.

## Features

- **Voice Interaction**: Communicate with the assistant using natural language.
- **Face Recognition**: Personalized greetings and interactions based on recognized faces.
- **Task Management**: Retrieve and manage daily schedules.
- **News Updates**: Fetch the latest news headlines from an external API.
- **System Reports**: Access system information such as battery status and CPU usage.
- **Web Search**: Perform web searches and open applications based on user commands.

## Project Structure

```
satkara-ai-assistant
├── src
│   ├── satkara_full.py          # Main entry point of the application
│   ├── command_router.py        # Handles various commands
│   ├── utils                    # Utility functions
│   │   ├── __init__.py
│   │   ├── speak_utils.py       # Text-to-speech functionality
│   │   ├── schedule_utils.py    # Schedule management
│   │   ├── news_utils.py        # News fetching
│   │   ├── api_utils.py         # External API calls
│   │   ├── memory_utils.py      # Memory management
│   │   ├── face_utils.py        # Face recognition
│   │   └── system_utils.py      # System information retrieval
│   └── types
│       └── index.ts             # TypeScript types and interfaces
├── data
│   ├── memory.json              # Long-term memory storage
│   └── known_faces              # Directory for known face images
├── schedule.json                # Local schedule data
├── requirements.txt             # Project dependencies
└── README.md                    # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd satkara-ai-assistant
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the assistant, execute the following command:
```
python src/satkara_full.py
```

Follow the voice prompts to interact with the assistant. You can ask for your schedule, the latest news, or engage in a chat.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.