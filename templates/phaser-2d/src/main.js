import Phaser from 'phaser';
import { GAME } from './core/Constants.js';
import { GameScene } from './scenes/GameScene.js';
new Phaser.Game({ type: Phaser.AUTO, parent: 'app', width: GAME.WIDTH, height: GAME.HEIGHT, backgroundColor: GAME.BACKGROUND, scene:[GameScene], scale:{mode:Phaser.Scale.FIT,autoCenter:Phaser.Scale.CENTER_BOTH} });
