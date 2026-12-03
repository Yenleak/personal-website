/* Runs before CSS paints: marks that JavaScript is available, so reveal
   animations only hide content when they can also show it. */
document.documentElement.classList.add('js');
