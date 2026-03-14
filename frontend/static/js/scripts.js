function toggleRegister() {
    const authForm = document.getElementById('authForm');
    const registerForm = document.getElementById('registerForm');
    if (authForm && registerForm) {
        if (authForm.style.display === 'none') {
            authForm.style.display = 'block';
            registerForm.style.display = 'none';
        } else {
            authForm.style.display = 'none';
            registerForm.style.display = 'block';
        }
    }
}
function enableDarkMode() {
    document.body.classList.add('dark-mode');
    localStorage.setItem('darkMode', 'enabled');
}

// Disable Dark Mode
function disableDarkMode() {
    document.body.classList.remove('dark-mode');
    localStorage.setItem('darkMode', 'disabled'); 
}



function goToDashboard() {
    window.location.href = 'dashboard.html'; 
}

async function logout() {
    localStorage.removeItem("access_token"); 
    alert("You have been logged out.");
    window.location.href = 'index.html'; 
}

async function fetchBudgets() {
    const response = await fetch('http://localhost:5000/budget', {  
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("access_token")}`
        },
    });

    if (response.ok) {
        return await response.json();
    } else {
        throw new Error('Failed to fetch budgets.');
    }
}

async function fetchTransactions() {
    try {
        const token = localStorage.getItem('access_token'); 
        if (!token) {
            console.error('User not authenticated');
            return [];
        }

        const response = await fetch('http://127.0.0.1:5000/transactions', {
            method: 'GET',
            headers: {
                'Authorization': `Bearer ${token}`, 
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const data = await response.json();
            return data.transactions; 
        } else {
            
            const errorData = await response.json();
            console.error('Error fetching transactions:', errorData.message || 'Unknown error');
            return []; 
        }
    } catch (error) {
        console.error('An error occurred while fetching transactions:', error);
        return []; 
    }
}





async function fetchNotifications() {
    const response = await fetch('http://localhost:5000/notifications', {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("access_token")}`
        },
    });
    
    if (!response.ok) {
        alert('Failed to load notifications. Please try again.');
        return [];
    }
    
    const data = await response.json();
    return data.notifications || []; 
}


async function displayNotifications(notifications) {
    const notificationList = document.getElementById('notificationList');
    
    
    notificationList.innerHTML = '';

    if (notifications.length === 0) {
        notificationList.innerHTML = '<p>No notifications available.</p>';
        return;
    }

    notifications.forEach((notification) => {
        const notificationDiv = document.createElement('div');
        notificationDiv.classList.add('notification');
        notificationDiv.innerHTML = `
            <p><strong>Message:</strong> ${notification.message}</p>
            <p><strong>Status:</strong> ${notification.read ? 'Read' : 'Unread'}</p>
            <button onclick="markAsRead('${notification._id}')">Mark as Read</button>
            <hr />
        `;
        notificationList.appendChild(notificationDiv);
    });
}


async function loadNotifications() {
    const notifications = await fetchNotifications();
    displayNotifications(notifications);
}

// Function to mark a notification as read
async function markAsRead(notificationId) {
    const response = await fetch(`http://localhost:5000/notification/${notificationId}`, {
        method: 'PUT',
        headers: {
            'Authorization': `Bearer ${localStorage.getItem("access_token")}`,
            'Content-Type': 'application/json'
        }
    });

    if (response.ok) {
        alert('Notification marked as read!');
        loadNotifications(); 
    } else {
        alert('Failed to mark notification as read.');
    }
}

async function loadBudgets() {
    try {
        const response = await fetch('http://localhost:5000/budgets', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem("access_token")}` 
            },
        });

        if (!response.ok) {
            console.error('Failed to load budgets:', response.statusText);
            document.getElementById('budgetList').innerHTML = '<p>Error loading budgets. Please try again.</p>';
            return;
        }

        const data = await response.json();
        console.log('Budget data received:', data); 
        const budgetList = document.getElementById('budgetList');
        budgetList.innerHTML = ''; 
        
        if (data.budgets && Array.isArray(data.budgets)) {
            data.budgets.forEach(budget => {
                
                const amount = typeof budget.amount === 'string' ? Number(budget.amount) : budget.amount;

                const div = document.createElement('div');
                div.innerHTML = `
                    <div>
                        <span>Category: ${budget.category}, Amount: ${amount}</span>
                        <button onclick="updateBudget('${budget._id}', '${budget.category}', ${amount})">Update</button>
                        <button onclick="deleteBudget('${budget._id}')">Delete</button>
                    </div>`;
                budgetList.appendChild(div);
            });
        } else {
            budgetList.innerHTML = '<p>No budgets available.</p>';
        }
    } catch (error) {
        console.error('Error loading budgets:', error);
        document.getElementById('budgetList').innerHTML = '<p>Error loading budgets. Please try again later.</p>';
    }
}


async function createBudget(budgetName, budgetAmount) {
    try {
        const response = await fetch('http://localhost:5000/budget', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem("access_token")}` 
            },
            body: JSON.stringify({ amount: budgetAmount, category: budgetName }), 
        });

        
        if (response.ok) {
            alert('Budget created successfully.');
            loadBudgets(); 
        } else {
           
            const errorData = await response.json(); 
            alert(`Failed to create budget: ${errorData.message || 'Please try again.'}`);
        }
    } catch (error) {
        console.error('Error creating budget:', error);
        alert('An unexpected error occurred. Please try again later.');
    }
}


async function updateBudget(id, category, amount) {
    const newAmount = prompt('Enter new amount for ' + category, amount);

    
    if (newAmount !== null && parseFloat(newAmount) >= 0) {
        try {
            const response = await fetch(`http://localhost:5000/budget/${id}`, {  
                method: 'PUT',
                headers: { 
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${localStorage.getItem("access_token")}`
                },
                body: JSON.stringify({ amount: newAmount })
            });

            if (response.ok) {
                loadBudgets();  // Refresh budget list
            } else {
                alert('Error updating budget.');
            }
        } catch (error) {
            console.error('Error updating budget:', error);
            alert('Failed to update budget. Please try again.');
        }
    } else {
        alert('Amount cannot be negative. Please enter a valid amount.');
    }
}


async function deleteBudget(budgetId) {
    try {
        const response = await fetch(`http://localhost:5000/budget/${budgetId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem("access_token")}`
            }
        });

        const responseData = await response.text(); // Get response as text
        console.log('Raw response:', responseData); // Log the raw response

        if (!response.ok) {
            throw new Error('Failed to delete budget');
        }

        // If response is valid JSON, parse it"
        const jsonResponse = JSON.parse(responseData);
        console.log(jsonResponse); // Log the parsed JSON response

        // Reload budgets after deletion
        loadBudgets();
    } catch (error) {
        console.error('Error deleting budget:', error);
        alert('Failed to delete budget');
    }
}



async function loadTransactions() {
    const transactions = await fetchTransactions();  // Now it returns the transactions
    const transactionList = document.getElementById('transactionList');
    
    if (transactionList) {
        transactionList.innerHTML = ''; // Clear existing list

        transactions.forEach(transaction => {
            const div = document.createElement('div');
            div.innerHTML = `
                <div>
                    <span>${transaction.description}: ${transaction.amount} (${transaction.transaction_type})</span>
                    <button onclick="updateTransaction('${transaction._id}', '${transaction.description}', '${transaction.amount}', '${transaction.transaction_type}')">Update</button>
                    <button onclick="deleteTransaction('${transaction._id}')">Delete</button>
                </div>`;
            transactionList.appendChild(div);
        });
    }
}



window.updateTransaction = async function(transactionId, currentDescription, currentAmount, currentType) {
    const newAmount = parseFloat(prompt(`Enter new amount for ${currentDescription}`, currentAmount));
    const newDescription = prompt(`Enter new description for the transaction`, currentDescription);
    const newType = prompt(`Enter new type for the transaction (income/expense/investment)`, currentType);

    // Validate the new amount to ensure it is a valid number and non-negative
    if (isNaN(newAmount) || newAmount < 0) {
        alert('Please enter a valid, non-negative number for the amount.');
        return; // Exit the function if the amount is not valid
    }

    if (newDescription && newType) {
        const requestBody = {
            amount: newAmount,
            description: newDescription,
            category: newType // Ensure this matches the server's expected parameter
        };

        console.log(`Updating transaction ${transactionId} with data:`, requestBody);

        const response = await fetch(`http://localhost:5000/transaction/${transactionId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem("access_token")}`
            },
            body: JSON.stringify(requestBody),
        });

        if (response.ok) {
            alert('Transaction updated successfully.');
            loadTransactions();  // Reload the transactions
        } else {
            const errorText = await response.text(); // Get the response text
            console.error('Error response:', errorText); // Log the error response
            alert(`Failed to update transaction. Server responded: ${errorText}`);
        }
    }
};






window.deleteTransaction = async function(transactionId) {
    const response = await fetch(`http://localhost:5000/transaction/${transactionId}`, {
        method: 'DELETE',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("access_token")}`  // Changed to "token" for consistency
        },
    });

    if (response.ok) {
        alert('Transaction deleted successfully.');
        loadTransactions();  // Reload the transactions
    } else {
        alert('Failed to delete transaction. Please try again.');
    }
};

async function fetchFinancialStatements(userId, statementType) {
    const response = await fetch(`http://localhost:5000/financial-statements?user_id=${userId}&statement_type=${statementType}`, {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("access_token")}` // Ensure the token is stored in localStorage
        },
    });

    if (!response.ok) {
        if (response.status === 404) {
            alert(`No transactions found for user_id: ${userId}.`);
        } else {
            alert('Failed to fetch financial statements. Please try again.');
        }
        return null; // Return null on error to handle it in the calling function
    }

    return await response.json(); // Return the JSON response if successful
}

async function viewFinancialStatements() {
    const user_id = localStorage.getItem("user_id"); // Ensure user_id is saved in localStorage
    if (!user_id) {
        alert('User ID is not found in localStorage. Please log in first.');
        return;
    }

    const statement_type = prompt("Enter the type of statement (balance_sheet, cash_flow, transaction_record):");

    const statements = await fetchFinancialStatements(user_id, statement_type);
    if (statements) {
        displayFinancialStatements(statements, statement_type); // Pass statement_type for display formatting
    }
}

function displayFinancialStatements(statements, statementType) {
    const statementsList = document.getElementById('statementsList');
    statementsList.innerHTML = ''; // Clear existing list

    const div = document.createElement('div');
    div.innerHTML = `
        <h3>${statementType.replace('_', ' ').toUpperCase()}</h3>
        <pre>${JSON.stringify(statements, null, 2)}</pre>
    `;
    statementsList.appendChild(div);
}




// Main event listener for DOM content loaded
// Check and enable dark mode before the DOM is fully loaded


document.addEventListener('DOMContentLoaded', () => {
    if (localStorage.getItem('darkMode') === 'enabled') {
        enableDarkMode();
    }
    console.log(document.getElementById('budgetForm')); // Check if it's null
    console.log(document.getElementById('budgetName')); // Check if it's null
    console.log(document.getElementById('budgetAmount')); // Check if it's null

    // Login functionality
    const authForm = document.getElementById('authForm');
    if (authForm) {
        authForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;

            const response = await fetch('http://localhost:5000/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ username, password }),
            });

            if (response.ok) {
                const data = await response.json();
                localStorage.setItem("access_token", data.access_token); // Store token for future requests
                localStorage.setItem("user_id", username); // Store the username as user_id
                goToDashboard();
            } else {
                alert('Login failed. Please check your credentials.');
            }
        });
    }

    // Registration functionality
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const newUsername = document.getElementById('newUsername').value;
            const newPassword = document.getElementById('newPassword').value;

            const response = await fetch('http://localhost:5000/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ username: newUsername, password: newPassword }),
            });

            if (response.ok) {
                alert('Registration successful. Please log in.');
                toggleRegister();
            } else {
                alert('Registration failed. Please try again.');
            }
        });
    }

    // Budget Form Handling
    const budgetForm = document.getElementById('budgetForm');
    if (budgetForm) {
        budgetForm.addEventListener('submit', async (e) => {
            e.preventDefault();
        
            const budgetName = document.getElementById('budgetName').value.trim(); // Trim whitespace
            const budgetAmount = parseFloat(document.getElementById('budgetAmount').value.trim()); // Parse and trim whitespace

            // Validation: Check for positive budget amount
            if (isNaN(budgetAmount) || budgetAmount <= 0) {
                alert('Please enter a positive amount for the budget.');
                return; // Stop form submission if the amount is not positive
            }

            // Call createBudget function if validation passes
            await createBudget(budgetName, budgetAmount);
        });

        loadBudgets(); // Load budgets on page load
    }

    // Transaction Form Handling
    const transactionForm = document.getElementById('transactionForm');
    if (transactionForm) {
        transactionForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            // Fetching values from the form
            const description = document.getElementById('transactionDescription').value;
            const amount = parseFloat(document.getElementById('transactionAmount').value); // Ensure amount is a number
            const type = document.getElementById('transactionType').value; // Dropdown for transaction type
            const category = document.getElementById('transactionCategory').value; // Input/dropdown for category

            // Validation: Check for positive amount
            if (amount <= 0) {
                alert('Please enter a positive amount for the transaction.');
                return; // Stop the form submission if the amount is not positive
            }

            // Sending POST request to the backend
            const response = await fetch('http://localhost:5000/transaction', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${localStorage.getItem("access_token")}` // Use "access_token" for consistency
                },
                body: JSON.stringify({ description, amount, transaction_type: type, category }), // Added category
            });

            if (response.ok) {
                alert('Transaction created successfully.');
                loadTransactions(); // Refresh the transaction list
            } else {
                const errorData = await response.json(); // Get error message from response
                alert(`Failed to create transaction: ${errorData.message || 'Please try again.'}`); // Display error message
            }
        });

        loadTransactions(); // Load transactions on page load
    }

    // Load notifications on page load
    loadNotifications();
    document.getElementById('viewFinancialStatements').addEventListener('click', viewFinancialStatements);

    // Notification bell click functionality (no longer redirects)
    const notificationBell = document.getElementById('notificationBell');
    if (notificationBell) {
        notificationBell.addEventListener('click', () => {
            alert('You have new notifications!');
        });
    }

    // Dark Mode Toggle Button functionality
    const darkModeToggle = document.getElementById('darkModeToggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', () => {
            // Toggle dark mode based on current state
            if (document.body.classList.contains('dark-mode')) {
                disableDarkMode();
            } else {
                enableDarkMode();
            }
        });
    }
});