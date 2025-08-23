# Common Waste Coding Challenge 🌤️

Welcome to Common Waste's IT Intern coding challenge! We're excited to see what you can build :)

## 📋 Overview

Your mission is to create a **small weather dashboard that showcases your ability to connect different systems together**. Think of it as building a mini full-stack integration project that combines data from multiple APIs and presents it through a clean web interface.

### The Challenge: Weather & Image Integration Tool

Build a web application that:
1. **Takes user input** - Allow users to enter a city name (or select from a dropdown)
2. **Fetches weather data** - Get current weather information for that city
3. **Fetches related imagery** - Find an appropriate image based on the weather or location
4. **Displays everything beautifully** - Present the combined data in a clean, user-friendly interface

## 🎯 What We're Looking For

This challenge is designed to showcase skills you'll use in the role:
- **API Integration** - Working with external services (like you'll do with Odoo integrations)
- **Full-stack thinking** - Both frontend and backend considerations
- **Python proficiency** - Backend logic and data processing
- **Problem-solving** - How you handle errors and edge cases
- **Documentation** - Clear explanations of your approach

## 📋 Requirements

### Frontend
- Create a web interface where users can input a city name
- Display results in a clean, intuitive format (think dashboard or card layout)
- Handle user interactions smoothly

### Backend (Python Preferred)
- Build a web service (Flask, FastAPI, Django, or similar)
- Integrate with a **weather API** (OpenWeatherMap, WeatherAPI, etc.)
- Integrate with an **image API** (Unsplash, Pexels, etc.)
- Process and combine data from both APIs

### Data Processing & Logic
- Parse JSON responses from APIs
- Add some "smart" logic (e.g., if temp < 32°F, categorize as "cold" when finding an image)
- Use weather conditions or location to influence image selection

### Error Handling
- Handle cases like "city not found"
- Graceful API error handling
- User-friendly error messages

## 🛠️ Technical Flexibility

**Languages & Frameworks:** While we'd love to see some Python, you're welcome to use any languages or frameworks you're comfortable with. Popular choices include:
- **Backend:** Python (Flask/FastAPI), Node.js, PHP, etc.
- **Frontend:** Server-side templating from backend (Jinja2), vanilla JS, React, Vue, etc.
- **Styling:** CSS, Bootstrap, Tailwind, etc.

**AI Tools:** You are welcome to use AI tools during your research and development process. Since we are evaluating your problem-solving skills though, please let us know how you used AI in your project either in your project README or within code comments. This could include:
- Which AI tools you used (ChatGPT, Claude, GitHub Copilot, etc.)
- How you used them (debugging, code generation, research, etc.)
- Specific areas where AI helped (API integration, CSS styling, error handling, etc.)

## 📝 Deliverables

### Required Files
1. **README.md** - Your project documentation (see below, or template in `SUBMISSION_TEMPLATE.md`)
2. **Source code** - All your application files
3. **Requirements/Dependencies** - How to install and run your project

### Your README Should Include:
- **Project description** - What your app does
- **Setup instructions** - Step-by-step how to run it
- **API keys setup** - How to configure external APIs
- **Features implemented** - What works and what doesn't
- **AI assistance used** - Where and how you used AI tools
- **Architecture notes** - Brief overview of your approach
- **Known issues/limitations** - What could be improved

## 🌟 Bonus Features (Optional)

Want to go above and beyond? Here are some ideas:
- **Caching** - Store API results temporarily to reduce calls
- **Multiple cities** - Allow users to compare several locations
- **Responsive design** - Mobile-friendly interface
- **Data visualization** - Charts or graphs of weather data
- **Location detection** - Auto-detect user's city
- **Deployment** - Host it on Heroku, Vercel, Cloudflare, etc.
- **Any other cool feature** you think would be awesome!

## 📅 Timeline & Expectations

**Duration:** You have **one full week** from when you gain access to this repo.

**Time Investment:** This shouldn't take your entire week! We expect this might take 6-12 hours spread across several days, giving you flexibility around your schedule.

**Completion Level:** **It's perfectly okay if you only complete part of the challenge.** We care much more about:
- **Quality over quantity**
- **Clear documentation of your approach**
- **How you handle problems you encounter**
- **Code organization and readability**

## 📤 Submission Process

1. **Fork this repository** or create a copy
2. **Build your solution** in your forked repo
3. **Share your repo** with the GitHub user `PhysCorp`
4. **Send us an email** once you've completed your work

**Note:** We'll still consider your submission even if the code doesn't run perfectly. However, a working demo will help us better evaluate your work, so please include clear setup instructions!

## ❓ Need Help?

If you have questions about the requirements or run into technical issues with the challenge setup, feel free to reach out. We want you to succeed!

## 📚 Helpful Resources

### Weather APIs
- [OpenWeatherMap](https://openweathermap.org/api) - Free tier available
- [WeatherAPI](https://www.weatherapi.com/) - Free tier available

### Image APIs
- [Unsplash](https://unsplash.com/developers) - Free tier available
- [Pexels](https://www.pexels.com/api/) - Free tier available

### Python Web Frameworks
- [Flask Quickstart](https://flask.palletsprojects.com/quickstart/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)

---

**Good luck, and we're excited to see what you create!**

---

Built with ❤️ for our client in waste management

*This challenge is part of the Common Waste IT Intern interview process, with technical evaluation support from Computer Motivators.*