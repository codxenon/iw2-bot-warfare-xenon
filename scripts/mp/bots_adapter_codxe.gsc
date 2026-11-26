init()
{
	level.bot_builtins[ "printconsole" ] = ::do_printconsole;
	level.bot_builtins[ "botaction" ] = ::do_botaction;
	level.bot_builtins[ "botstop" ] = ::do_botstop;
	level.bot_builtins[ "botmovement" ] = ::do_botmovement;
	level.bot_builtins[ "isbot" ] = ::do_isbot;
	level.bot_builtins[ "botangles" ] = ::do_botangles;
	level.bot_builtins[ "botweapon" ] = ::do_botweapon;
	level.bot_builtins[ "isonladder" ] = ::do_isonladder;
	level.bot_builtins[ "ismantling" ] = ::do_ismantling;
}

do_printconsole( text )
{
	printconsole( text );
}

do_botaction( action )
{
	self botaction( action );
}

do_botstop()
{
	self botstop();
}

do_botmovement( forward, right )
{
	self botmovement( forward, right );
}

do_isbot()
{
	return self isbot();
}

do_botangles( angles )
{
	self botangles( angles );
}

do_botweapon( weapon )
{
	// The stock selection server command updates the bot's next user command.
	self switchtoweapon( weapon );
}

do_ismantling()
{
	return self ismantling();
}

do_isonladder()
{
	return self isonladder();
}
