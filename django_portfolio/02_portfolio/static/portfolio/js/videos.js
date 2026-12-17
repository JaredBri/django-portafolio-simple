document.querySelectorAll('.modal').forEach(modal => {
    modal.addEventListener('shown.bs.modal', () => {
        const video = modal.querySelector('video');
        if (video) video.play();
    });
    modal.addEventListener('hidden.bs.modal', () => {
        const video = modal.querySelector('video');
        if (video) {
            video.pause();
            video.currentTime = 0;
        }
    });
});
