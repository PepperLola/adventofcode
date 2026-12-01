year="$(date +'%Y')"
day=$(($(date +'%-d') + 1))

pushd "$year" > /dev/null || exit

printf "Creating %s/day%d...\n" "$year" "$day"
cp -r template "day$day"

popd > /dev/null || return
