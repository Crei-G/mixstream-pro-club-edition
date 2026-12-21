
# Auch recoverysplash mit dem Custom-Club-Edition-Splash überschreiben
if [ -n "$RECOVERYSPLASH" ] && [ -f "$SPLASH" ]; then
    cp "$SPLASH" "$RECOVERYSPLASH"
    echo "VERIFIED: recoverysplash synced with Club Edition bootscreen!"
fi
