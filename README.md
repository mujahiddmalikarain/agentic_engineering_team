# Trading Account Management System

A complete trading account management system built using CrewAI with multiple AI agents working together to design, implement, test, and create a user interface for a trading simulation platform.

## 🚀 What Was Implemented

### 1. **AI-Powered Development Process**
This project uses CrewAI to orchestrate multiple AI agents that work together to build a complete software solution:

- **Engineering Lead Agent**: Designs the system architecture and specifications
- **Backend Engineer Agent**: Implements the core Python module
- **Frontend Engineer Agent**: Creates a Gradio web interface
- **Test Engineer Agent**: Writes comprehensive unit tests

### 2. **Core System - Account Management (`accounts.py`)**
A complete trading account management system with the following features:

#### **Account Operations**
- Create account with initial funds
- Deposit and withdraw funds
- Buy and sell shares with real-time pricing
- Portfolio value calculation
- Profit/loss tracking

#### **Business Logic**
- Prevents negative balance withdrawals
- Prevents buying shares without sufficient funds
- Prevents selling shares you don't own
- Tracks all transactions with timestamps
- Real-time portfolio valuation

#### **Share Price Integration**
- Built-in `get_share_price()` function
- Supports AAPL, TSLA, GOOGL with fixed test prices
- Extensible for real-time price feeds

### 3. **Web Interface (`app.py`)**
A comprehensive Gradio-based web application with:

#### **User Interface Features**
- **Account Creation**: Set up account with initial funds
- **Fund Management**: Deposit and withdraw money
- **Trading Operations**: Buy and sell shares
- **Portfolio Monitoring**: View holdings and transaction history
- **Analytics**: Track total portfolio value and profit/loss

#### **Interface Design**
- Tabbed interface for easy navigation
- Real-time feedback for all operations
- Error handling with user-friendly messages
- JSON output for structured data display

### 4. **Comprehensive Testing (`test_accounts.py`)**
Complete unit test suite covering:

#### **Test Coverage**
- Account creation and initialization
- Deposit and withdrawal operations
- Share buying and selling
- Portfolio value calculations
- Profit/loss calculations
- Error handling for edge cases
- Transaction history tracking

#### **Test Features**
- Edge case testing (negative amounts, insufficient funds)
- Boundary condition testing
- Integration testing between components
- Mock data for consistent testing

### 5. **System Design Documentation (`accounts.py_design.md`)**
Detailed technical documentation including:

- Class and method specifications
- Function signatures and parameters
- Business logic requirements
- Integration points and dependencies
- Error handling strategies

## 🏗️ Architecture

```
Trading Account Management System
├── accounts.py          # Core business logic
├── app.py              # Gradio web interface
├── test_accounts.py    # Unit test suite
└── accounts.py_design.md # Technical documentation
```

## 🛠️ Technology Stack

- **Backend**: Python 3.10+
- **AI Framework**: CrewAI with multiple specialized agents
- **Web Interface**: Gradio
- **Testing**: Python unittest framework
- **LLM Integration**: OpenAI GPT-4o and Anthropic Claude

## 🚀 How to Run

### Prerequisites
```bash
# Install dependencies
uv sync
```

### Running the Web Application
```bash
cd output
python app.py
```

### Running Tests
```bash
cd output
python -m pytest test_accounts.py
# or
python test_accounts.py
```

### Running the CrewAI Process
```bash
crewai run
```

## 📊 Features Demonstrated

### 1. **Multi-Agent AI Development**
- Shows how multiple AI agents can collaborate
- Demonstrates specialized agent roles
- Illustrates AI-driven software development workflow

### 2. **Complete Software Lifecycle**
- Requirements analysis and design
- Implementation and testing
- User interface development
- Documentation generation

### 3. **Real-World Application**
- Practical trading simulation system
- Production-ready code structure
- Comprehensive error handling
- User-friendly interface

## 🎯 Key Achievements

1. **Automated Development**: Entire system built by AI agents working together
2. **Production Ready**: Clean, tested, and documented code
3. **User Friendly**: Intuitive web interface for all operations
4. **Extensible**: Easy to add new features or integrate real price feeds
5. **Well Tested**: Comprehensive test coverage for reliability

## 🔧 Configuration

The system uses YAML configuration files for:
- Agent specifications and roles
- Task definitions and workflows
- LLM model assignments
- Output file configurations

## 📈 Future Enhancements

- Real-time stock price integration
- Multiple account support
- Advanced analytics and reporting
- Database persistence
- User authentication
- Mobile app interface

---

*This project demonstrates the power of AI-driven development using CrewAI to create a complete, production-ready software solution.*