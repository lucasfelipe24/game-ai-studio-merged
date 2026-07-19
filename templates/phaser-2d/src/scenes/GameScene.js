import Phaser from 'phaser';
import { GAME } from '../core/Constants.js';
import { GameState } from '../core/GameState.js';

export class GameScene extends Phaser.Scene {
  constructor() { super('game'); }
  create() {
    GameState.reset(); GameState.running = true;
    this.add.text(GAME.WIDTH/2, GAME.HEIGHT/2, 'Replace this baseline with the complete game', {fontSize:'28px',color:'#ffffff'}).setOrigin(0.5);
  }
}
