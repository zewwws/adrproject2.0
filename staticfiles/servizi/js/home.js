    // simple JS that could be used later for interactive behaviors
        document.addEventListener('DOMContentLoaded', function(){
        // example: add hover class
        document.querySelectorAll('.card').forEach(function(c){
        c.addEventListener('mouseenter', function(){ c.classList.add('is-hover') });
        c.addEventListener('mouseleave', function(){ c.classList.remove('is-hover') });
        });
        });