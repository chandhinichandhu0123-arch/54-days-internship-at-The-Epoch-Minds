#!/bin/bash
mkdir -p DailyNotes
DATE=$(date +%Y-%m-%d)
touch "DailyNotes/notes-$DATE.txt"
echo "Your daily notes file is ready"