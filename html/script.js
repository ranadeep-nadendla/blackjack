document.addEventListener('DOMContentLoaded', () => {
    const startBtn = document.getElementById('start-btn');
    const hitBtn = document.getElementById('hit-btn');
    const standBtn = document.getElementById('stand-btn');
    const message = document.getElementById('message');
    const playerCards = document.getElementById('player-cards');
    const dealerCards = document.getElementById('dealer-cards');
    const playerSumElement = document.getElementById('player-sum');
    const dealerSumElement = document.getElementById('dealer-sum');

    startBtn.addEventListener('click', startGame);
    hitBtn.addEventListener('click', hit);
    standBtn.addEventListener('click', stand);

    function startGame() {
        fetch('/start_game', { method: 'POST' })
            .then(response => response.json())
            .then(data => {
                updateUI(data);
                startBtn.disabled = true;
                hitBtn.disabled = false;
                standBtn.disabled = false;
                message.textContent = '';
            });
    }

    function hit() {
        fetch('/hit', { method: 'POST' })
            .then(response => response.json())
            .then(data => {
                playerCards.appendChild(createCardElement(data.new_card));
                playerSumElement.textContent = data.player_value;
                if (data.game_over) {
                    endGame('You bust! Dealer wins.');
                }
            });
    }

    function stand() {
        fetch('/stand', { method: 'POST' })
            .then(response => response.json())
            .then(data => {
                dealerCards.innerHTML = '';
                data.dealer_hand.forEach(card => dealerCards.appendChild(createCardElement(card)));
                dealerSumElement.textContent = data.dealer_value;
                playerSumElement.textContent = data.player_value;
                endGame(getWinnerMessage(data.winner));
            });
    }

    function updateUI(data) {
        playerCards.innerHTML = '';
        dealerCards.innerHTML = '';
        data.player_hand.forEach(card => playerCards.appendChild(createCardElement(card)));
        data.dealer_hand.forEach((card, index) => {
            if (index === 0) {
                dealerCards.appendChild(createCardElement(card));
            } else {
                dealerCards.appendChild(createCardBackElement());
            }
        });
        playerSumElement.textContent = data.player_value;
        dealerSumElement.textContent = '?';
    }

    function createCardElement(card) {
        const cardElement = document.createElement('div');
        cardElement.className = 'card';
        if (card.suit === '♥' || card.suit === '♦') {
            cardElement.classList.add('red');
        }

        const valueTop = document.createElement('div');
        valueTop.className = 'value';
        valueTop.textContent = card.value;

        const suit = document.createElement('div');
        suit.className = 'suit';
        suit.textContent = card.suit;

        const valueBottom = document.createElement('div');
        valueBottom.className = 'value-bottom';
        valueBottom.textContent = card.value;

        cardElement.appendChild(valueTop);
        cardElement.appendChild(suit);
        cardElement.appendChild(valueBottom);

        return cardElement;
    }

    function createCardBackElement() {
        const cardElement = document.createElement('div');
        cardElement.className = 'card';
        cardElement.style.backgroundColor = '#b0c4de';
        return cardElement;
    }

    function endGame(msg) {
        message.textContent = msg;
        hitBtn.disabled = true;
        standBtn.disabled = true;
        startBtn.disabled = false;
    }

    function getWinnerMessage(winner) {
        if (winner === 'Player') return 'You win!';
        if (winner === 'Dealer') return 'Dealer wins!';
        return 'It\'s a tie!';
    }
});